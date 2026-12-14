
import argparse
import base64
import csv
import json
import re
import time
from pathlib import Path

import requests


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

MODEL = "gemma4:12b"
OLLAMA_URL = "http://localhost:11434/api/generate"

BASE_DIR = Path(__file__).resolve().parent
SOURCE_CSV = BASE_DIR / "results" / "qwen3vl_realworldqa_full.csv"

OUTPUT_DIR = BASE_DIR / "results" / "gemma4_12b_realworldqa"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CHECKPOINT_FILE = OUTPUT_DIR / "checkpoint.jsonl"
RAW_FILE = OUTPUT_DIR / "benchmark_results.jsonl"
FINAL_CSV = OUTPUT_DIR / "benchmark_results.csv"
REPORT_FILE = OUTPUT_DIR / "benchmark_report.md"


# --------------------------------------------------
# ANSWER NORMALIZATION AND SCORING
# --------------------------------------------------

def normalize(text):
    text = str(text).strip().lower()
    text = re.sub(r"[^\w\s]", "", text)
    return " ".join(text.split())


def score_answer(response, ground_truth):
    response = str(response).strip()
    ground_truth = str(ground_truth).strip()

    # Multiple-choice answers: A, B, C or D
    if re.fullmatch(r"[A-Da-d]", ground_truth):
        match = re.search(r"\b([A-D])\b", response.upper())
        if match:
            predicted = match.group(1)
            return predicted == ground_truth.upper(), predicted

    # Yes/No answers
    if ground_truth.lower() in ("yes", "no"):
        match = re.search(r"\b(yes|no)\b", response.lower())
        if match:
            predicted = match.group(1).capitalize()
            return predicted.lower() == ground_truth.lower(), predicted

    # Other answers: normalized exact match or answer prefix
    normalized_response = normalize(response)
    normalized_truth = normalize(ground_truth)

    correct = (
        normalized_response == normalized_truth
        or normalized_response.startswith(normalized_truth + " ")
    )

    return correct, response


# --------------------------------------------------
# CHECKPOINT AND OUTPUT MANAGEMENT
# --------------------------------------------------

def load_completed():
    completed = {}

    if CHECKPOINT_FILE.exists():
        with CHECKPOINT_FILE.open("r", encoding="utf-8") as file:
            for line in file:
                if not line.strip():
                    continue

                record = json.loads(line)

                if record.get("status") == "success":
                    completed[str(record["dataset_index"])] = record

    return completed


def save_record(record):
    with RAW_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

    if record["status"] == "success":
        with CHECKPOINT_FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")


def export_csv(records):
    if not records:
        return

    fieldnames = [
        "dataset_index",
        "image",
        "image_path",
        "question",
        "ground_truth",
        "raw_response",
        "predicted_answer",
        "correct",
        "inference_seconds",
        "status",
        "error",
        "model",
        "scoring_method",
    ]

    with FINAL_CSV.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


# --------------------------------------------------
# GEMMA INFERENCE
# --------------------------------------------------

def ask_gemma(image_path, question):
    with open(image_path, "rb") as image_file:
        image_base64 = base64.b64encode(image_file.read()).decode("utf-8")

    payload = {
        "model": MODEL,
        "prompt": question,
        "images": [image_base64],
        "think": False,
        "stream": False,
        "keep_alive": "5m",
        "options": {
            "temperature": 0
        }
    }

    start_time = time.perf_counter()

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=300
    )

    response.raise_for_status()
    result = response.json()

    elapsed = time.perf_counter() - start_time

    return result.get("response", "").strip(), elapsed


# --------------------------------------------------
# MAIN BENCHMARK
# --------------------------------------------------

def main(limit=None):
    if not SOURCE_CSV.exists():
        raise FileNotFoundError(f"Source CSV not found: {SOURCE_CSV}")

    with SOURCE_CSV.open("r", encoding="utf-8-sig", newline="") as file:
        dataset = list(csv.DictReader(file))

    if limit:
        dataset = dataset[:limit]

    completed = load_completed()
    records = list(completed.values())

    total = len(dataset)
    correct_count = sum(1 for r in records if r["correct"])
    processed_count = 0

    print("=" * 60)
    print("GEMMA 4 12B - REALWORLDQA BENCHMARK")
    print("=" * 60)
    print(f"Model: {MODEL}")
    print(f"Questions in this run: {total}")
    print(f"Already completed: {len(completed)}")
    print(f"Thinking: Disabled")
    print("=" * 60)

    for position, row in enumerate(dataset, start=1):
        dataset_index = str(row["dataset_index"])

        if dataset_index in completed:
            print(f"[{position}/{total}] Already completed - skipping")
            continue

        image_path = Path(row["image_path"])
        question = row["question"]
        ground_truth = row["ground_truth"]

        print(f"\n[{position}/{total}] Dataset index: {dataset_index}")

        record = {
            "dataset_index": dataset_index,
            "image": row["image"],
            "image_path": str(image_path),
            "question": question,
            "ground_truth": ground_truth,
            "raw_response": "",
            "predicted_answer": "",
            "correct": False,
            "inference_seconds": 0,
            "status": "error",
            "error": "",
            "model": MODEL,
            "scoring_method": "normalized_exact_match_or_answer_prefix",
        }

        try:
            if not image_path.exists():
                raise FileNotFoundError(f"Image not found: {image_path}")

            answer, elapsed = ask_gemma(image_path, question)
            is_correct, predicted = score_answer(answer, ground_truth)

            record.update({
                "raw_response": answer,
                "predicted_answer": predicted,
                "correct": is_correct,
                "inference_seconds": round(elapsed, 3),
                "status": "success",
            })

            print(f"Ground truth: {ground_truth}")
            print(f"Gemma answer: {answer}")
            print(f"Correct: {is_correct}")
            print(f"Inference time: {elapsed:.2f} seconds")

        except Exception as error:
            record["error"] = str(error)
            print(f"ERROR: {error}")

        save_record(record)

        if record["status"] == "success":
            completed[dataset_index] = record
            records = list(completed.values())
            correct_count = sum(1 for r in records if r["correct"])

        export_csv(records)
        processed_count += 1

        if processed_count > 0:
            print(
                f"Progress: {len(completed)} successful | "
                f"Correct: {correct_count}"
            )

    records = list(completed.values())
    export_csv(records)

    if records:
        accuracy = sum(r["correct"] for r in records) / len(records) * 100
        average_time = sum(
            r["inference_seconds"] for r in records
        ) / len(records)

        report = f"""# Gemma 4 12B RealWorldQA Benchmark

- Model: {MODEL}
- Dataset: RealWorldQA test split
- Successful samples: {len(records)}
- Correct answers: {sum(r["correct"] for r in records)}
- Accuracy: {accuracy:.2f}%
- Average inference time: {average_time:.2f} seconds
- Thinking: Disabled
- Temperature: 0
- Scoring: Normalized exact match or answer prefix

This is a local Ollama evaluation using the existing Qwen RealWorldQA
question and image mapping. It is not an official benchmark reproduction.
"""

        REPORT_FILE.write_text(report, encoding="utf-8")

        print("\n" + "=" * 60)
        print("BENCHMARK SUMMARY")
        print("=" * 60)
        print(f"Successful samples: {len(records)}")
        print(f"Correct answers: {sum(r['correct'] for r in records)}")
        print(f"Accuracy: {accuracy:.2f}%")
        print(f"Average inference time: {average_time:.2f} seconds")
        print(f"Results folder: {OUTPUT_DIR}")
        print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit the number of dataset rows for a pilot run."
    )
    args = parser.parse_args()

    main(limit=args.limit)
