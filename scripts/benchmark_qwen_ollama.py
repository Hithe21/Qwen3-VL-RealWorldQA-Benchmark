import time
import base64
import re
import csv
import string
import requests
from io import BytesIO
from pathlib import Path
from datasets import load_dataset

MODEL = "qwen3-vl:8b-instruct-q4_K_M"
API = "http://localhost:11434/api/chat"
SAMPLE_COUNT = 20

def normalize(value):
    value = str(value).strip().lower()
    return " ".join(value.translate(
        str.maketrans("", "", string.punctuation)
    ).split())

def evaluate(prediction, ground_truth):
    gt = str(ground_truth).strip().upper()
    response = str(prediction).strip()

    # Multiple-choice answers: A, B, C, D
    if re.fullmatch(r"[A-D]", gt):
        match = re.match(r"^\s*([A-D])(?:[\s.!,:]|$)", response, re.I)
        return match.group(1).upper() == gt if match else False

    # Yes / No answers
    if gt in ("YES", "NO"):
        match = re.match(r"^\s*(YES|NO)\b", response, re.I)
        return match.group(1).upper() == gt if match else False

    # Numeric, colour, object and other short answers
    return normalize(response) == normalize(ground_truth)

dataset = load_dataset("xai-org/RealworldQA", split="test")
results = []

for i in range(SAMPLE_COUNT):
    sample = dataset[i]
    buffer = BytesIO()
    sample["image"].save(buffer, format="JPEG")
    image_data = base64.b64encode(buffer.getvalue()).decode("utf-8")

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

    print(f"\nTesting image {i + 1}/{SAMPLE_COUNT}...")
    start = time.time()

    try:
        response = requests.post(API, json=payload, timeout=600)
        response.raise_for_status()
        output = response.json()["message"]["content"].strip()
        elapsed = round(time.time() - start, 2)

        correct = evaluate(output, sample["answer"])

        print("Ground truth:", sample["answer"])
        print("Qwen response:", output)
        print("Correct:", correct)
        print("Inference time:", elapsed, "seconds")

        results.append({
            "image": i + 1,
            "ground_truth": sample["answer"],
            "raw_response": output,
            "correct": correct,
            "inference_seconds": elapsed,
            "error": ""
        })

    except Exception as e:
        print("Error:", str(e))
        results.append({
            "image": i + 1,
            "ground_truth": sample["answer"],
            "raw_response": "",
            "correct": False,
            "inference_seconds": "",
            "error": str(e)
        })

output_dir = Path("../../../results")
output_dir.mkdir(parents=True, exist_ok=True)
output_file = output_dir / "qwen3vl_realworldqa_sample20.csv"

with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

valid = [r for r in results if not r["error"]]
accuracy = (
    sum(r["correct"] for r in valid) / len(valid) * 100
    if valid else 0
)
times = [r["inference_seconds"] for r in valid]

print("\n========== BENCHMARK SUMMARY ==========")
print("Total samples:", len(results))
print("Successful inferences:", len(valid))
print("Correct answers:", sum(r["correct"] for r in valid))
print("Accuracy:", round(accuracy, 2), "%")
print("Average inference time:",
      round(sum(times) / len(times), 2) if times else "N/A", "seconds")
print("Results saved to:", output_file.resolve())

