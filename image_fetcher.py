import base64
import os
import threading
from io import BytesIO
from typing import List, Optional
from urllib.parse import unquote, urlparse

import boto3
import dotenv
import requests
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError
from PIL import Image
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

dotenv.load_dotenv()

HTTP_RETRYABLE_STATUS_CODES = (429, 500, 502, 503, 504)
HTTP_RETRYABLE_EXCEPTIONS = (
    requests.ConnectionError,
    requests.ReadTimeout,
    requests.exceptions.SSLError,
)
S3_CREDENTIAL_ERROR_CODES = {
    "AccessDenied",
    "InvalidAccessKeyId",
    "InvalidToken",
    "SignatureDoesNotMatch",
}
S3_NOT_FOUND_ERROR_CODES = {"404", "NoSuchKey", "NotFound"}

_session_lock = threading.Lock()
_http_session: Optional[requests.Session] = None

_s3_lock = threading.Lock()
_s3_client = None
_s3_bucket: Optional[str] = None
_s3_disabled_reason: Optional[str] = None


def getenv_first(*names: str) -> Optional[str]:
    for name in names:
        value = os.getenv(name)
        if value:
            return value
    return None


def get_http_session() -> requests.Session:
    global _http_session
    if _http_session is not None:
        return _http_session

    with _session_lock:
        if _http_session is not None:
            return _http_session

        session = requests.Session()
        retry = Retry(
            total=5,
            connect=5,
            read=5,
            status=5,
            backoff_factor=1.0,
            status_forcelist=HTTP_RETRYABLE_STATUS_CODES,
            allowed_methods=frozenset({"GET", "HEAD"}),
            respect_retry_after_header=True,
        )
        adapter = HTTPAdapter(
            max_retries=retry,
            pool_connections=32,
            pool_maxsize=32,
        )
        session.mount("https://", adapter)
        session.mount("http://", adapter)
        session.headers.update(
            {
                "User-Agent": "Ta_pipeline/1.0",
                "Connection": "keep-alive",
            }
        )
        _http_session = session
        return session


def disable_s3(reason: str) -> None:
    global _s3_client, _s3_bucket, _s3_disabled_reason
    if _s3_disabled_reason is None:
        print(f"S3 fetch disabled: {reason}")
    _s3_disabled_reason = reason
    _s3_client = None
    _s3_bucket = None


def get_s3_client_and_bucket():
    global _s3_client, _s3_bucket, _s3_disabled_reason

    if _s3_disabled_reason is not None:
        return None, None

    if _s3_client is not None and _s3_bucket is not None:
        return _s3_client, _s3_bucket

    with _s3_lock:
        if _s3_disabled_reason is not None:
            return None, None

        if _s3_client is not None and _s3_bucket is not None:
            return _s3_client, _s3_bucket

        bucket = getenv_first("PIPELINE_S3_BUCKET", "S3_BUCKET", "BUCKET_NAME", "bucket")
        access_key = getenv_first(
            "PIPELINE_AWS_ACCESS_KEY_ID",
            "AWS_ACCESS_KEY_ID",
            "aws_access_key_id",
        )
        secret_key = getenv_first(
            "PIPELINE_AWS_SECRET_ACCESS_KEY",
            "AWS_SECRET_ACCESS_KEY",
            "aws_secret_access_key",
        )
        region = getenv_first(
            "PIPELINE_AWS_REGION",
            "AWS_REGION",
            "REGION_NAME",
            "aws_region",
            "region",
        )

        if not all((bucket, access_key, secret_key, region)):
            return None, None

        session = boto3.session.Session(
            aws_access_key_id=access_key,
            aws_secret_access_key=secret_key,
            region_name=region,
        )
        _s3_client = session.client(
            "s3",
            config=Config(
                retries={"max_attempts": 4, "mode": "standard"},
                connect_timeout=10,
                read_timeout=30,
            ),
        )
        _s3_bucket = bucket
        return _s3_client, _s3_bucket


def is_data_url(source: str) -> bool:
    return source.startswith("data:")


def decode_data_url(source: str) -> bytes:
    if "," not in source:
        raise ValueError("Invalid data URL")
    header, payload = source.split(",", 1)
    if ";base64" not in header:
        raise ValueError("Only base64 data URLs are supported")
    return base64.b64decode(payload)


def s3_key_candidates_from_url(source_url: str) -> List[str]:
    parsed = urlparse(source_url)
    key = unquote(parsed.path.lstrip("/"))
    if not key:
        return []

    candidates = [key]
    parts = key.split("/")

    for index, part in enumerate(parts):
        if part.lower() == "image":
            for replacement in ("image", "IMAGE"):
                if parts[index] == replacement:
                    continue
                updated_parts = list(parts)
                updated_parts[index] = replacement
                candidates.append("/".join(updated_parts))

    deduped: List[str] = []
    seen = set()
    for candidate in candidates:
        if candidate not in seen:
            seen.add(candidate)
            deduped.append(candidate)
    return deduped


def fetch_bytes_via_s3(source_url: str) -> Optional[bytes]:
    client, bucket = get_s3_client_and_bucket()
    if client is None or bucket is None:
        return None

    for key in s3_key_candidates_from_url(source_url):
        try:
            response = client.get_object(Bucket=bucket, Key=key)
            return response["Body"].read()
        except ClientError as exc:
            error = exc.response.get("Error", {})
            code = error.get("Code", "Unknown")
            if code in S3_NOT_FOUND_ERROR_CODES:
                continue
            if code in S3_CREDENTIAL_ERROR_CODES:
                disable_s3(f"{code}: {error.get('Message', '')}".strip())
                return None
            raise
        except BotoCoreError:
            return None

    return None


def fetch_bytes_via_http(source_url: str) -> bytes:
    last_error = None
    session = get_http_session()

    for _ in range(3):
        try:
            response = session.get(source_url, timeout=(10, 30))
            response.raise_for_status()
            return response.content
        except HTTP_RETRYABLE_EXCEPTIONS as exc:
            last_error = exc
        except requests.HTTPError:
            raise

    if last_error is not None:
        raise last_error
    raise RuntimeError(f"Unable to fetch image: {source_url}")


def fetch_image_bytes(source_url: str) -> bytes:
    if is_data_url(source_url):
        return decode_data_url(source_url)

    s3_bytes = fetch_bytes_via_s3(source_url)
    if s3_bytes is not None:
        return s3_bytes

    return fetch_bytes_via_http(source_url)


def fetch_image(source_url: str) -> Image.Image:
    return Image.open(BytesIO(fetch_image_bytes(source_url))).convert("RGBA")


def image_to_data_url(image: Image.Image, format_name: str = "PNG") -> str:
    buffer = BytesIO()
    image.save(buffer, format=format_name)
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    return f"data:image/{format_name.lower()};base64,{encoded}"
