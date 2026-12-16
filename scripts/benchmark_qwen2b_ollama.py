
import argparse
import base64
import csv
import json
import os
import re
import string
import time
from datetime import datetime
from pathlib import Path

import requests
from datasets import load_dataset

MODEL = "qwen3-vl:2b"
API = "http://localhost:11434/api/chat"
DATASET_NAME = "xai-org/RealworldQA"
DATASET_SPLIT = "test"

# Save all Qwen 2B results inside VLM_Benchmark/results
PROJECT_ROOT = Path(r"C:\Users\hithe\Desktop\VLM_Benchmark")
RESULTS_DIR = PROJECT_ROOT / "results"
IMAGE_DIR = RESULTS_DIR / "qwen3vl_2b_realworldqa_images"
CHECKPOINT_FILE = RESULTS_DIR / "qwen3vl_2b_realworldqa.jsonl"
CSV_FILE = RESULTS_DIR / "qwen3vl_2b_realworldqa.csv"

FIELDNAMES = [
    "dataset_index", "image", "image_path", "question",
    "ground_truth", "raw_response", "correct",
    "inference_seconds", "status", "error",
    "model", "scoring_method", "timestamp"
]


def normalize(value):
    value = str(value).strip().lower()
    return " ".join(
        value.translate(str.maketrans("", "", string.punctuation)).split()
    )


def evaluate(prediction, ground_truth):
    gt = str(ground_truth).strip().upper()
    response = str(prediction).strip()

    if re.fullmatch(r"[A-D]", gt):
        match = re.match(r"^\s*([A-D])(?:[\s.!,:]|$)", response, re.I)
        return match.group(1).upper() == gt if match else False

    if gt in ("YES", "NO"):
        match = re.match(r"^\s*(YES|NO)\b", response, re.I)
        return match.group(1).upper() == gt if match else False

    return normalize(response) == normalize(ground_truth)


def load_checkpoint():
    records = []

    if CHECKPOINT_FILE.exists():
        with open(CHECKPOINT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    records.append(json.loads(line))
                except json.JSONDecodeError:
                    print("Warning: Ignoring an incomplete checkpoint line.")

    return records


def save_record(record):
    with open(CHECKPOINT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def update_csv(records):
    latest = {}

    for record in records:
        latest[record["dataset_index"]] = record

    ordered = [latest[i] for i in sorted(latest)]

    with open(CSV_FILE, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(ordered)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit the run to the first N samples."
    )
    args = parser.parse_args()

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading RealWorldQA dataset...")
    dataset = load_dataset(DATASET_NAME, split=DATASET_SPLIT)

    total = len(dataset)
    run_count = min(args.limit, total) if args.limit else total

    print("Dataset samples:", total)
    print("Samples targeted:", run_count)
    print("Model:", MODEL)
    print("Results folder:", RESULTS_DIR)

    records = load_checkpoint()

    completed = {
        r["dataset_index"]
        for r in records
        if r.get("status") == "success"
        and r.get("model") == MODEL
    }

    print("Previously completed samples:", len(completed))

    try:
        check = requests.get(
            "http://localhost:11434/api/tags", timeout=10
        )
        check.raise_for_status()
    except Exception as e:
        print("Cannot connect to Ollama. Make sure Ollama is running.")
        print("Details:", str(e))
        return

    session = requests.Session()

    try:
        for i in range(run_count):
            if i in completed:
                print(f"\nSkipping sample {i + 1}: already completed.")
                continue

            sample = dataset[i]
            image_path = IMAGE_DIR / f"sample_{i + 1:04d}.jpg"

            if not image_path.exists():
                sample["image"].convert("RGB").save(
                    image_path, format="JPEG", quality=95
                )

            image_data = base64.b64encode(
                image_path.read_bytes()
            ).decode("utf-8")

            payload = {
                "model": MODEL,
                "messages": [{
                    "role": "user",
                    "content": sample["question"],
                    "images": [image_data]
                }],
                "stream": False,
                "options": {"temperature": 0}
            }

            print(f"\nTesting sample {i + 1}/{run_count}...")
            start = time.time()

            try:
                response = session.post(
                    API, json=payload, timeout=600
                )
                response.raise_for_status()

                output = response.json()["message"]["content"].strip()
                elapsed = round(time.time() - start, 2)
                correct = evaluate(output, sample["answer"])

                record = {
                    "dataset_index": i,
                    "image": i + 1,
                    "image_path": str(image_path.resolve()),
                    "question": str(sample["question"]),
                    "ground_truth": str(sample["answer"]),
                    "raw_response": output,
                    "correct": correct,
                    "inference_seconds": elapsed,
                    "status": "success",
                    "error": "",
                    "model": MODEL,
                    "scoring_method": "normalized_exact_match_or_answer_prefix",
                    "timestamp": datetime.now().astimezone().isoformat()
                }

                print("Ground truth:", sample["answer"])
                print("Qwen response:", output)
                print("Correct:", correct)
                print("Inference time:", elapsed, "seconds")

            except Exception as e:
                elapsed = round(time.time() - start, 2)

                record = {
                    "dataset_index": i,
                    "image": i + 1,
                    "image_path": str(image_path.resolve()),
                    "question": str(sample["question"]),
                    "ground_truth": str(sample["answer"]),
                    "raw_response": "",
                    "correct": False,
                    "inference_seconds": elapsed,
                    "status": "error",
                    "error": str(e),
                    "model": MODEL,
                    "scoring_method": "normalized_exact_match_or_answer_prefix",
                    "timestamp": datetime.now().astimezone().isoformat()
                }

                print("Error:", str(e))

            save_record(record)
            records.append(record)
            update_csv(records)

            if record["status"] == "success":
                completed.add(i)
                print("Checkpoint saved.")
            else:
                print("Error saved. This sample can be retried later.")

    except KeyboardInterrupt:
        print("\nBenchmark interrupted. Saved results are preserved.")

    finally:
        session.close()
        update_csv(records)

    latest = {}
    for r in records:
        if r.get("model") == MODEL and r["dataset_index"] < run_count:
            latest[r["dataset_index"]] = r

    successful = [
        r for r in latest.values()
        if r.get("status") == "success"
    ]

    correct_count = sum(bool(r["correct"]) for r in successful)
    accuracy = (
        correct_count / len(successful) * 100 if successful else 0
    )
    times = [r["inference_seconds"] for r in successful]

    print("\n========== BENCHMARK SUMMARY ==========")
    print("Dataset size:", total)
    print("Samples targeted:", run_count)
    print("Successful inferences:", len(successful))
    print("Correct answers:", correct_count)
    print("Accuracy:", round(accuracy, 2), "%")
    print(
        "Average inference time:",
        round(sum(times) / len(times), 2) if times else "N/A",
        "seconds"
    )
    print("Checkpoint:", CHECKPOINT_FILE)
    print("CSV:", CSV_FILE)
    print("Images:", IMAGE_DIR)


if __name__ == "__main__":
    main()
