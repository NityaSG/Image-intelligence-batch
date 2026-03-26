import copy
import json
import os
import time

import dotenv
from openai import (
    APIConnectionError,
    APIStatusError,
    APITimeoutError,
    OpenAI,
    AzureOpenAI,
    RateLimitError,
)

from apparels_dict import get_apparel_features, get_apparel_types
from fabrics_pattern_dict import fabrics, pattern
from tools_dict import (
    clothes_female,
    clothes_male,
    fundamental_features,
    level_2_tools,
    level_4_tools,
    level_5_tools,
)

dotenv.load_dotenv()

MODEL_NAME = os.getenv("APPAREL_MODEL_NAME", "gpt-4.1")
APPAREL_AZURE_ENDPOINT = os.getenv(
    "APPAREL_AZURE_ENDPOINT",
    "https://ich-southindia-resource.cognitiveservices.azure.com/",
)
APPAREL_AZURE_API_KEY = os.getenv("APPAREL_AZURE_API_KEY")
GENDER_MODEL_NAME = os.getenv("GENDER_MODEL_NAME", "gpt-5.4-mini")
GENDER_BASE_URL = os.getenv("GENDER_BASE_URL")
GENDER_API_KEY = os.getenv("GENDER_API_KEY")
OPENAI_RETRY_ATTEMPTS = 5
OPENAI_RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}

if not APPAREL_AZURE_API_KEY:
    raise RuntimeError("Missing APPAREL_AZURE_API_KEY in environment.")
if not GENDER_BASE_URL:
    raise RuntimeError("Missing GENDER_BASE_URL in environment.")
if not GENDER_API_KEY:
    raise RuntimeError("Missing GENDER_API_KEY in environment.")

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint=APPAREL_AZURE_ENDPOINT,
    api_key=APPAREL_AZURE_API_KEY,
)
gender_client = OpenAI(
    base_url=GENDER_BASE_URL,
    api_key=GENDER_API_KEY,
)


def _parse_tool_arguments(response):
    return json.loads(response.choices[0].message.tool_calls[0].function.arguments)


def _is_retryable_openai_error(exc: Exception) -> bool:
    if isinstance(exc, (RateLimitError, APIConnectionError, APITimeoutError)):
        return True
    if isinstance(exc, APIStatusError):
        return getattr(exc, "status_code", None) in OPENAI_RETRYABLE_STATUS_CODES
    return False


def _create_completion_with_retries(*, client_instance=None, **kwargs):
    last_error = None
    active_client = client_instance or client

    for attempt in range(1, OPENAI_RETRY_ATTEMPTS + 1):
        try:
            return active_client.chat.completions.create(**kwargs)
        except Exception as exc:
            last_error = exc
            if attempt >= OPENAI_RETRY_ATTEMPTS or not _is_retryable_openai_error(exc):
                raise
            time.sleep(min(20, 2 ** (attempt - 1)))

    raise RuntimeError("OpenAI completion failed after retries.") from last_error


def extract_level_0(img_url):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a fashion expert, your job is to provide the detailed "
                "description of a particular feature asked by the user in the "
                "image provided by the user"
            ),
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "Extract all the features in the image"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        client_instance=gender_client,
        model=GENDER_MODEL_NAME,
        temperature=0,
        messages=messages,
        tools=fundamental_features,
        tool_choice={
            "type": "function",
            "function": {"name": "detect_feature_from_image"},
        },
    )
    return _parse_tool_arguments(response)


def extract_level_1_m(img_url):
    messages = [
        {
            "role": "system",
            "content": (
                "you are a fashion expert, your job is to tell whether a class "
                "of apparel or dress is present in the image or not by using "
                "detect_clothes_present_in_male tool. Make sure that you select "
                "only one apparel class for a given apparel. for example if a "
                "kurta is present return only kurta and not dress as well. make "
                "sure you return the most probable class only. Strictly select "
                "option given in the function calling enum list"
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        " what classes of dresses are present in the image. "
                        "always select from the enum options provided to you in "
                        "the tool calling parameters. Do not provide response "
                        "which is not in enum value"
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        model=MODEL_NAME,
        temperature=0,
        messages=messages,
        tools=clothes_male,
    )
    return _parse_tool_arguments(response)


def extract_level_1_f(img_url):
    messages = [
        {
            "role": "system",
            "content": (
                "you are a fashion expert, your job is to tell whether a class "
                "of apparel or dress is present in the image or not by using "
                "detect_clothes_present_in_female tool. Make sure that you "
                "select only one apparel class for a given apparel. Make sure "
                "that you select only one apparel class for a given apparel. for "
                "example if a kurta is present return only kurta and not dress "
                "as well. make sure you return the most probable class . If "
                "there is a saree it usually also has a tops as well for example "
                "choli or blouse. Strictly select option given in the function "
                "calling enum list.PLEASE Do not assume presence of an outfit if "
                "it is completely not visible "
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        " what classes of apparel are present in the image? "
                        "select true only once for an apparel.example : if a "
                        "piece of apparel appears to be kurta then make sure its "
                        "only kurta is true and other probable things are false. "
                        "For lower wear pay special attention as they might be "
                        "partially visible. always select from the enum options "
                        "provided to you in the tool calling parameters. Do not "
                        "provide response which is not in enum value. if an "
                        "apparel is not present in the frame or only slightly "
                        "present then select false for that apparel even if the "
                        "general understanding might say it might be present"
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        model=MODEL_NAME,
        messages=messages,
        tools=clothes_female,
    )
    return _parse_tool_arguments(response)


def extract_level_2(img_url, gender, apparel):
    tools = copy.deepcopy(level_2_tools)
    tools[0]["function"]["parameters"]["properties"].update(
        get_apparel_types(gender, apparel)
    )
    tools[0]["function"]["parameters"]["properties"].update(
        get_apparel_features(gender, apparel)
    )
    messages = [
        {
            "role": "system",
            "content": (
                "You are a fashion expert, your job is to identify types and "
                "features of the apparel in the image provided by the user by "
                "strictly using the options provided to you in the tools enum "
                "list. If it is not present there then select None. if something "
                "is not visible properly to make descision make sure to select "
                "none instead.Strictly select option given in the function "
                "calling enum list. please do not provide anything outsid ethe "
                "list of options provided to you. Please return None if the "
                "provided image doesnt have enough details to make a descision, "
                "for example if the image contains only till thighs of a person, "
                "you can not determine the length of the bottomwear, unless from "
                "the image it is visible that it was a shorts"
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Extract all the features in the image. always select "
                        "from the enum options provided to you in the tool "
                        "calling parameters. Do not provide response which is "
                        "not in enum value"
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
        tool_choice={
            "type": "function",
            "function": {"name": "detect_type_and_features"},
        },
    )
    return _parse_tool_arguments(response)


def extract_level_3(img_url, gender, apparel):
    try:
        tools = copy.deepcopy(level_2_tools)
        tools[0]["function"]["parameters"]["properties"].update(
            get_apparel_types(gender, apparel)
        )
        tools[0]["function"]["parameters"]["properties"].update(
            get_apparel_features(gender, apparel)
        )
        messages = [
            {
                "role": "system",
                "content": (
                    f"You are a fashion expert, your job is to identify types "
                    f"and features of the {apparel} in the image provided by the "
                    "user. if something is not visible properly to make descision "
                    "make sure to select none instead. Do not assume an output "
                    "just by guessing the remaining part of a feature out of "
                    "picture frame. Please make sure that your output reflects a "
                    "fashion expert's output. Strictly select option given in the "
                    "function calling enum list"
                ),
            },
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "Extract all the features in the image. always "
                            "select from the enum options provided to you in the "
                            "tool calling parameters. Do not provide response "
                            "which is not in enum value"
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": img_url,
                            "detail": "high",
                        },
                    },
                ],
            },
        ]
        response = _create_completion_with_retries(
            model=MODEL_NAME,
            messages=messages,
            tools=tools,
            tool_choice={
                "type": "function",
                "function": {"name": "detect_type_and_features"},
            },
        )
        return _parse_tool_arguments(response)
    except Exception as exc:
        print(f"Level 3 extraction failed for {apparel}: {exc}")
        return None


def extract_level_4(img_url, apparel):
    tools = copy.deepcopy(level_4_tools)
    tools[0]["function"]["parameters"]["properties"] = fabrics
    messages = [
        {
            "role": "system",
            "content": (
                f"You are a fashion expert, your job is to identify print/"
                f"pattern and fabric of the {apparel} in the image provided by "
                f"the user. Do not provide for other apparel in picture except "
                f"{apparel}. Strictly select option given in the function "
                "calling enum list"
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        f"Extract all the print/pattern and fabric of {apparel} "
                        "in the image. always select from the enum options "
                        "provided to you in the tool calling parameters. Do not "
                        "provide response which is not in enum value"
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
        tool_choice={
            "type": "function",
            "function": {"name": "detect_print_and_fabrics"},
        },
    )
    return _parse_tool_arguments(response)


def extract_level_5(img_url, apparel):
    tools = copy.deepcopy(level_5_tools)
    tools[0]["function"]["parameters"]["properties"]["pattern"] = pattern[apparel]
    messages = [
        {
            "role": "system",
            "content": (
                f"You are a fashion expert, your job is to identify print/"
                f"pattern of the {apparel} family in the image provided by the "
                "user. Strictly select option given in the function calling enum "
                "list"
            ),
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        f"Extract all the print/pattern of {apparel} family in "
                        "the image. always select from the enum options provided "
                        "to you in the tool calling parameters. Do not provide "
                        "response which is not in enum value"
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": img_url,
                        "detail": "high",
                    },
                },
            ],
        },
    ]
    response = _create_completion_with_retries(
        model=MODEL_NAME,
        messages=messages,
        tools=tools,
        tool_choice={
            "type": "function",
            "function": {"name": "detect_print"},
        },
    )
    return _parse_tool_arguments(response)
