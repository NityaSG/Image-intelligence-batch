import base64
import json
import os
import time
from io import BytesIO
from typing import List, Optional

import dotenv
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    AzureOpenAI,
    RateLimitError,
)
from PIL import Image, ImageDraw
from Pylette import extract_colors
from rembg import remove

from image_fetcher import fetch_image

dotenv.load_dotenv()

COLOUR_AZURE_ENDPOINT = os.getenv(
    "COLOUR_AZURE_ENDPOINT",
    "https://ich-southindia-resource.cognitiveservices.azure.com/",
)
COLOUR_AZURE_API_KEY = os.getenv("COLOUR_AZURE_API_KEY")
COLOUR_MODEL_NAME = os.getenv("COLOUR_MODEL_NAME", "gpt-4.1")

if not COLOUR_AZURE_API_KEY:
    raise RuntimeError("Missing COLOUR_AZURE_API_KEY in environment.")

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=COLOUR_AZURE_ENDPOINT,
    api_key=COLOUR_AZURE_API_KEY,
)

COLOR_COMPLETION_ATTEMPTS = 5
COLOR_RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


def rgb_to_hex(rgb):
    rgb_tuple = tuple(map(int, rgb))
    return "#%02x%02x%02x" % rgb_tuple


def image_to_png_bytes(image: Image.Image) -> bytes:
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def coerce_to_image(image_data, fallback_image: Image.Image) -> Image.Image:
    if isinstance(image_data, Image.Image):
        return image_data.convert("RGBA")
    if isinstance(image_data, (bytes, bytearray)):
        return Image.open(BytesIO(image_data)).convert("RGBA")
    return fallback_image.convert("RGBA")


def build_palette_image_bytes(hex_codes: List[str]) -> bytes:
    palette = hex_codes or ["#808080"]
    swatch_width = 120
    swatch_height = 110
    label_height = 28
    width = swatch_width * len(palette)
    height = swatch_height + label_height

    palette_image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(palette_image)

    for index, color in enumerate(palette):
        left = index * swatch_width
        right = left + swatch_width
        draw.rectangle((left, 0, right, swatch_height), fill=color)
        draw.text((left + 8, swatch_height + 6), color, fill="black")

    return image_to_png_bytes(palette_image)


def extract_palette_hex_codes(segmented_image: Image.Image) -> List[str]:
    palette = extract_colors(
        image=image_to_png_bytes(segmented_image),
        palette_size=10,
        sort_mode="frequency",
    )
    hex_codes: List[str] = []
    for color in palette[:10]:
        hex_code = rgb_to_hex(color.rgb)
        if hex_code not in hex_codes:
            hex_codes.append(hex_code)
    return hex_codes


def is_retryable_color_error(exc: Exception) -> bool:
    if isinstance(exc, (RateLimitError, APIConnectionError, APITimeoutError)):
        return True
    if isinstance(exc, APIStatusError):
        return getattr(exc, "status_code", None) in COLOR_RETRYABLE_STATUS_CODES
    return False


def create_color_completion(messages):
    last_error = None

    for attempt in range(1, COLOR_COMPLETION_ATTEMPTS + 1):
        try:
            return client.chat.completions.create(
                model=COLOUR_MODEL_NAME,
                temperature=0,
                messages=messages,
                response_format={"type": "json_object"},
            )
        except Exception as exc:
            last_error = exc
            if attempt >= COLOR_COMPLETION_ATTEMPTS or not is_retryable_color_error(exc):
                raise
            time.sleep(min(20, 2 ** (attempt - 1)))

    raise RuntimeError("Colour completion failed after retries.") from last_error


def process_image_and_extract_colors(
    input_dict,
    image_url: str,
    source_image: Optional[Image.Image] = None,
    segmented_image: Optional[Image.Image] = None,
):
    apparels = list(input_dict.get("apparels", {}).keys())
    if not apparels:
        return input_dict

    if source_image is None:
        source_image = fetch_image(image_url)
    source_image = source_image.convert("RGBA")

    if segmented_image is None:
        try:
            segmented_image = remove(source_image)
        except Exception:
            segmented_image = source_image

    segmented_image = coerce_to_image(segmented_image, source_image)
    hex_codes = extract_palette_hex_codes(segmented_image)
    encoded_palette_image = base64.b64encode(
        build_palette_image_bytes(hex_codes)
    ).decode("utf-8")

    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "You are an apparel colour analyzer expert who tells "
                        "the colours of apparel present in an image. You are "
                        "provided with two images. The first image is the "
                        "subject and the second image has the sorted colour "
                        "palette of the first image's apparel with hex code "
                        "labels below it. For each apparel item "
                        f"({', '.join(apparels)}), identify at most 3 "
                        "distinct major dominant colours from the provided "
                        "palette. Return the hex codes in descending order "
                        "of their occurrence for each apparel item. Ignore "
                        "shadow shades of the same colour. Avoid picking "
                        "skin, hair, background, or near-black shadow tones "
                        "unless that dark colour is genuinely part of the "
                        "apparel. If the palette misses an apparel colour, "
                        "return the closest likely hex code. Return only a "
                        "valid JSON object with this shape: "
                        "{\"colors\": {\"Apparel Name\": [\"#112233\"]}}. "
                        "Use the apparel names exactly as provided."
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": image_url,
                        "detail": "high",
                    },
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/png;base64,{encoded_palette_image}",
                        "detail": "high",
                    },
                },
            ],
        }
    ]

    completion = create_color_completion(messages)

    content = completion.choices[0].message.content or "{}"
    parsed_response = json.loads(content)
    color_map = parsed_response.get("colors", {}) if isinstance(parsed_response, dict) else {}

    for apparel in apparels:
        input_dict["apparels"][apparel]["colours"] = [
            str(color) for color in color_map.get(apparel, [])
        ]

    return input_dict
