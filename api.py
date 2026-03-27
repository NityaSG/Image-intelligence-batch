import argparse
import csv
import json
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from io import BytesIO
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import dotenv
import requests
from fastapi import FastAPI, HTTPException
from PIL import Image
from pydantic import BaseModel
from rembg import remove

from colour import process_image_and_extract_colors
from image_fetcher import fetch_image, image_to_data_url
from utils import (
    extract_level_0,
    extract_level_1_f,
    extract_level_1_m,
    extract_level_3,
    extract_level_4,
)

dotenv.load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_BATCH_SIZE = 1000
DEFAULT_WORKERS = 10
VALID_GENDERS = {"male", "female", "other"}
GENDER_EXTRACTION_ATTEMPTS = 3
COLUMN_ALIASES = {
    "s3_url": (
        "s3url",
        "s3imageurl",
        "s3imagelink",
        "s3link",
        "image_link",
        "imagelink",
        "imageurl",
        "url",
        "cloudfronturl",
        "cdnurl",
    ),
    "meta_postId": ("metapostid", "metapost"),
}

app = FastAPI(title="Apparel and Color Analysis API")


class ImageInput(BaseModel):
    image_url: str


def normalize_header(header: str) -> str:
    return "".join(character.lower() for character in header if character.isalnum())


def resolve_column_name(fieldnames: List[str], aliases: Sequence[str], label: str) -> str:
    normalized = {
        normalize_header(fieldname): fieldname
        for fieldname in fieldnames
        if fieldname
    }
    for alias in aliases:
        if alias in normalized:
            return normalized[alias]
    raise ValueError(f"Unable to find the {label} column in CSV headers: {fieldnames}")


def discover_csv_path(explicit_csv: str | None) -> Path:
    if explicit_csv:
        csv_path = Path(explicit_csv)
        if not csv_path.is_absolute():
            csv_path = BASE_DIR / csv_path
        csv_path = csv_path.resolve()
        if not csv_path.exists():
            raise FileNotFoundError(f"CSV file not found: {csv_path}")
        return csv_path

    csv_files = sorted(BASE_DIR.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No CSV file found in {BASE_DIR}")
    if len(csv_files) > 1:
        raise ValueError(
            f"Multiple CSV files found in {BASE_DIR}. Pass --csv to choose one."
        )
    return csv_files[0]


def load_csv_rows(csv_path: Path) -> List[Dict[str, str]]:
    with csv_path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"CSV has no headers: {csv_path}")

        image_column = resolve_column_name(
            reader.fieldnames,
            COLUMN_ALIASES["s3_url"],
            "s3_url",
        )
        meta_column = resolve_column_name(
            reader.fieldnames,
            COLUMN_ALIASES["meta_postId"],
            "meta_postId",
        )

        rows: List[Dict[str, str]] = []
        for row in reader:
            if not row:
                continue
            source_url = (row.get(image_column) or "").strip()
            meta_post_id = (row.get(meta_column) or "").strip()
            if not source_url and not meta_post_id:
                continue
            normalized_row = {
                key: (value or "").strip()
                for key, value in row.items()
                if key
            }
            normalized_row["s3_url"] = source_url
            normalized_row["meta_postId"] = meta_post_id
            rows.append(normalized_row)
    return rows


def resolve_row_range(
    total_rows: int,
    start: int,
    end: int | None,
    batch_size: int,
) -> Tuple[int, int]:
    if total_rows <= 0:
        raise ValueError("CSV does not contain any data rows.")
    if start < 0:
        raise ValueError("--start must be 0 or greater.")
    if batch_size <= 0:
        raise ValueError("--batch-size must be greater than 0.")
    if start >= total_rows:
        raise ValueError(
            f"--start {start} is outside the available rows 0 to {total_rows - 1}."
        )

    effective_end = min(total_rows, start + batch_size) if end is None else min(total_rows, end)
    if effective_end <= start:
        raise ValueError(
            f"Effective range is empty after loading {total_rows} rows: start={start}, end={effective_end}."
        )
    return start, effective_end


def output_path_for(output_dir: Path, meta_post_id: str) -> Path:
    safe_meta_post_id = "".join(
        character if character.isalnum() or character in {"-", "_"} else "_"
        for character in (meta_post_id or "unknown_meta_post_id")
    )
    return output_dir / f"{safe_meta_post_id}.json"


def best_effort_remove_background(image: Image.Image) -> Image.Image:
    try:
        removed_image = remove(image)
        if isinstance(removed_image, Image.Image):
            return removed_image.convert("RGBA")
        if isinstance(removed_image, (bytes, bytearray)):
            return Image.open(BytesIO(removed_image)).convert("RGBA")
    except Exception:
        pass
    return image.convert("RGBA")


def extract_level_0_with_validation(model_image_url: str) -> Dict[str, Any]:
    last_error = None

    for attempt in range(1, GENDER_EXTRACTION_ATTEMPTS + 1):
        try:
            lv0_features = extract_level_0(model_image_url)
            if not isinstance(lv0_features, dict):
                raise ValueError(
                    f"Level 0 returned {type(lv0_features).__name__}, expected dict."
                )

            gender = lv0_features.get("gender")
            if gender not in VALID_GENDERS:
                raise ValueError(
                    f"Level 0 returned invalid gender {gender!r}. "
                    f"Expected one of {sorted(VALID_GENDERS)}."
                )

            return lv0_features
        except Exception as exc:
            last_error = exc
            if attempt < GENDER_EXTRACTION_ATTEMPTS:
                time.sleep(attempt)

    raise RuntimeError("Level 0 gender extraction failed after retries.") from last_error


def analyze_image_url(image_url: str) -> Dict[str, Any]:
    result: Dict[str, Any] = {"apparels": {}}

    image = fetch_image(image_url)
    image_no_bg = best_effort_remove_background(image)
    model_image_url = image_to_data_url(image)

    lv0_features = extract_level_0_with_validation(model_image_url)
    gender = lv0_features["gender"]
    result["gender"] = gender

    if gender == "male":
        lv1_features = extract_level_1_m(model_image_url)
    elif gender == "female":
        lv1_features = extract_level_1_f(model_image_url)
    else:
        lv1_features = {}
        try:
            lv1_features.update(extract_level_1_m(model_image_url) or {})
        except Exception:
            pass
        try:
            lv1_features.update(extract_level_1_f(model_image_url) or {})
        except Exception:
            pass

    apparels: List[str] = []
    for apparel, is_present in (lv1_features or {}).items():
        if is_present:
            apparels.append(apparel)
            result["apparels"][apparel] = {}

    if apparels:
        try:
            result = process_image_and_extract_colors(
                result,
                model_image_url,
                source_image=image,
                segmented_image=image_no_bg,
            )
        except Exception as exc:
            result["colour_error"] = str(exc)

    for apparel in apparels:
        try:
            lv3 = extract_level_3(model_image_url, gender, apparel)
            if lv3:
                result["apparels"][apparel].update(lv3)
        except Exception:
            result["apparels"][apparel]["attributes_error"] = "Level 3 extraction failed"

        try:
            print_fabric = extract_level_4(model_image_url, apparel) or {}
            if isinstance(print_fabric, dict):
                result["apparels"][apparel]["print_fabric"] = print_fabric
            else:
                result["apparels"][apparel]["print_fabric"] = {"raw": str(print_fabric)}
        except Exception:
            result["apparels"][apparel]["print_fabric"] = {
                "error": "Unable to fetch print/fabric details"
            }

        colours = result["apparels"][apparel].get("colours")
        if isinstance(colours, (list, tuple)):
            result["apparels"][apparel]["colours"] = [str(color) for color in colours]

    return result


@app.post("/analyze-image", summary="Analyze apparel and colors from an image URL")
def analyze_image(payload: ImageInput):
    try:
        return {"status": "success", "data": analyze_image_url(payload.image_url)}
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else 400
        raise HTTPException(status_code=status_code, detail=str(exc)) from exc
    except requests.RequestException as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"An error occurred: {exc}") from exc


@app.get("/")
def root():
    return {"message": "Batch runner ready"}


def process_csv_row(
    row_index: int,
    row: Dict[str, str],
    output_dir: Path,
    skip_existing: bool = False,
) -> Dict[str, Any]:
    meta_post_id = row.get("meta_postId") or f"row_{row_index}"
    image_url = row.get("s3_url") or row.get("image_link", "")
    output_path = output_path_for(output_dir, meta_post_id)

    if skip_existing and output_path.exists():
        return {
            "row_index": row_index,
            "meta_postId": meta_post_id,
            "status": "skipped",
            "output_path": str(output_path),
        }

    payload: Dict[str, Any] = {
        "row_index": row_index,
        "meta_postId": meta_post_id,
        "image_url": image_url,
    }

    try:
        if not image_url:
            raise ValueError("Missing s3_url for this CSV row.")
        payload["status"] = "success"
        payload["data"] = analyze_image_url(image_url)
    except Exception as exc:
        payload["status"] = "error"
        payload["error"] = str(exc)

    output_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return {
        "row_index": row_index,
        "meta_postId": meta_post_id,
        "status": payload["status"],
        "output_path": str(output_path),
        "error": payload.get("error"),
    }


def run_batch(
    rows: List[Dict[str, str]],
    start: int,
    end: int,
    output_dir: Path,
    workers: int,
    csv_path: Path,
    skip_existing: bool = False,
) -> Dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    selected_rows = list(enumerate(rows[start:end], start=start))
    counts: Counter[str] = Counter()
    failures: List[Dict[str, Any]] = []
    started_at = datetime.now().isoformat()

    max_workers = max(1, min(workers, len(selected_rows)))
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_row = {
            executor.submit(process_csv_row, row_index, row, output_dir, skip_existing): (
                row_index,
                row,
            )
            for row_index, row in selected_rows
        }

        for completed_count, future in enumerate(as_completed(future_to_row), start=1):
            row_result = future.result()
            counts[row_result["status"]] += 1

            if row_result["status"] == "error":
                failures.append(
                    {
                        "row_index": row_result["row_index"],
                        "meta_postId": row_result["meta_postId"],
                        "error": row_result.get("error"),
                    }
                )

            print(
                f"[{completed_count}/{len(selected_rows)}] "
                f"row={row_result['row_index']} "
                f"meta_postId={row_result['meta_postId']} "
                f"status={row_result['status']}",
                flush=True,
            )

    summary = {
        "csv_path": str(csv_path),
        "output_dir": str(output_dir),
        "started_at": started_at,
        "completed_at": datetime.now().isoformat(),
        "range": {
            "start": start,
            "end": end,
            "count": end - start,
        },
        "workers": max_workers,
        "counts": dict(counts),
        "failures": failures,
    }

    summary_path = output_dir / f"_batch_{start}_{end}_summary.json"
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Read the CSV present in this directory, process a row range, and "
            "write one JSON output per meta_postId into ./output."
        )
    )
    parser.add_argument(
        "--csv",
        default=None,
        help="Optional CSV filename or absolute path. If omitted, the script auto-detects the only CSV in this folder.",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=0,
        help="Zero-based start row index after the CSV header.",
    )
    parser.add_argument(
        "--end",
        type=int,
        default=None,
        help="Zero-based exclusive end row index. If omitted, --batch-size is used.",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        help="Number of rows to process when --end is not supplied.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_WORKERS,
        help="Number of images to process in parallel.",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Output directory for JSON files. Relative paths are resolved from this script's folder.",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Skip rows whose output JSON already exists.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Load the CSV and resolve the effective row range without processing images.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    csv_path = discover_csv_path(args.csv)
    rows = load_csv_rows(csv_path)
    start, end = resolve_row_range(len(rows), args.start, args.end, args.batch_size)

    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = (BASE_DIR / output_dir).resolve()

    print(
        f"Loaded {len(rows)} rows from {csv_path.name}. "
        f"Processing rows {start} to {end - 1} ({end - start} images) "
        f"with {args.workers} parallel workers.",
        flush=True,
    )
    print(f"Output directory: {output_dir}", flush=True)

    if args.dry_run:
        return 0

    summary = run_batch(
        rows=rows,
        start=start,
        end=end,
        output_dir=output_dir,
        workers=args.workers,
        csv_path=csv_path,
        skip_existing=args.skip_existing,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
