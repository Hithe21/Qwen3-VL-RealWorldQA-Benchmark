# Vision-Language Model Benchmark: RealWorldQA

A local benchmarking project evaluating the visual question-answering (VQA) performance of Qwen3-VL and Gemma 4 models using Ollama and the RealWorldQA test dataset.

## 1. Project Overview

This project evaluates locally running vision-language models (VLMs) on real-world image-based questions. The experiments use the `xai-org/RealworldQA` dataset from Hugging Face, specifically its test split containing 765 samples.

The primary objectives are to:

- Evaluate VLM accuracy on real-world visual question-answering tasks.
- Compare different model sizes and architectures.
- Measure local inference performance.
- Analyse model predictions and identify visual reasoning limitations.
- Evaluate models using a consistent dataset and document experimental configurations.

### Models Evaluated

| Model | Ollama Model Tag |
|---|---|
| Qwen3-VL 4B | `qwen3-vl:4b` |
| Qwen3-VL 8B | `qwen3-vl:8b-instruct-q4_K_M` |
| Gemma 4 12B | `gemma4:12b` |
| Gemma 4 E4B | `gemma4:e4b` |

All four experiments processed 765 RealWorldQA test samples. The Gemma 4 E4B experiment successfully processed all 765 samples.

**Important:** These are local Ollama-based evaluations using the Hugging Face dataset. They are not official reproductions of the benchmark evaluation pipelines used in the respective model research papers.

## 2. Benchmark Dataset

| Parameter | Details |
|---|---|
| Dataset | RealWorldQA |
| Hugging Face repository | `xai-org/RealworldQA` |
| Split | `test` |
| Total samples | 765 |
| Task | Visual Question Answering |
| Runtime | Ollama |

Dataset reference: https://huggingface.co/datasets/xai-org/RealworldQA

The dataset images are stored locally for evaluation and are not included in this repository.

## 3. Overall Benchmark Results

The following table summarises the results obtained from the four local experiments.

| Metric | Qwen3-VL 4B | Qwen3-VL 8B | Gemma 4 12B | Gemma 4 E4B |
|---|---:|---:|---:|---:|
| Total samples | 765 | 765 | 765 | 765 |
| Successful inferences | 764 | 765 | 765 | 765 |
| Failed inferences | 1 | 0 | 0 | 0 |
| Correct answers | 521 | 537 | 490 | 417 |
| Incorrect answers | 243 | 228 | 275 | 348 |
| Accuracy | **68.19%** | **70.20%** | **64.05%** | **54.51%** |
| Average inference time | 28.47 sec | 15.88 sec | 6.60 sec | 3.42 sec |

### Key Observations

- Qwen3-VL 8B achieved the highest measured accuracy at 70.20%.
- Qwen3-VL 4B achieved 68.19% accuracy.
- Gemma 4 12B achieved 64.05% accuracy.
- Gemma 4 E4B achieved 54.51% accuracy, with an average inference time of 3.42 seconds per sample.
- Among the four tested configurations, Gemma 4 E4B recorded the lowest average inference time.

These observations apply to the tested local configurations. Differences in model architecture, prompts, inference settings and evaluation implementations should be considered when interpreting the results. Inference times are measurements from individual runs, not controlled hardware-independent speed comparisons.

## 4. Individual Model Results

### 4.1 Qwen3-VL 8B

| Parameter | Configuration |
|---|---|
| Model | Qwen3-VL 8B |
| Ollama tag | `qwen3-vl:8b-instruct-q4_K_M` |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 537 |
| Incorrect answers | 228 |
| Failed inferences | 0 |
| Accuracy | **70.20%** |
| Average inference time | **15.88 seconds** |

### 4.2 Qwen3-VL 4B

| Parameter | Configuration |
|---|---|
| Model | Qwen3-VL 4B |
| Ollama tag | `qwen3-vl:4b` |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 521 |
| Incorrect answers | 243 |
| Failed inferences | 1 |
| Accuracy | **68.19%** |
| Average inference time | **28.47 seconds** |

### 4.3 Gemma 4 12B

| Parameter | Configuration |
|---|---|
| Model | Gemma 4 12B |
| Ollama tag | `gemma4:12b` |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 490 |
| Incorrect answers | 275 |
| Failed inferences | 0 |
| Accuracy | **64.05%** |
| Average inference time | **6.60 seconds** |

### 4.4 Gemma 4 E4B

| Parameter | Configuration |
|---|---|
| Model | Gemma 4 E4B |
| Ollama tag | `gemma4:e4b` |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 417 |
| Incorrect answers | 348 |
| Failed inferences | 0 |
| Accuracy | **54.51%** |
| Average inference time | **3.42 seconds** |
| Thinking | Disabled |
| Temperature | 0 |
| Scoring | Normalized exact match or answer prefix |

Detailed Gemma 4 E4B results:

- Report: `reports/benchmark_report_gemma4_e4b.md`
- CSV results: `results/gemma4_e4b_realworldqa/benchmark_results.csv`
- JSONL results: `results/gemma4_e4b_realworldqa/benchmark_results.jsonl`

The Gemma 4 E4B evaluation used the existing Qwen RealWorldQA question and image mapping with Ollama. It is a local evaluation, not an official benchmark reproduction.

## 5. Repository Structure

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   ├── benchmark_report_4b.md
│   ├── benchmark_report_8b.md
│   ├── benchmark_report_gemma4_12b.md
│   └── benchmark_report_gemma4_e4b.md
│
├── results/
│   └── gemma4_e4b_realworldqa/
│       ├── benchmark_results.csv
│       └── benchmark_results.jsonl
│
├── scripts/
│
├── README.md
└── requirements.txt
```

## 6. Evaluation Notes

- All experiments use the RealWorldQA test split containing 765 samples.
- Models are evaluated locally through Ollama.
- Accuracy is calculated using the project's answer-matching evaluation logic.
- Inference times depend on the local hardware, model configuration and runtime conditions.
- The results should be interpreted as experimental local evaluations rather than official benchmark scores.

## 7. Future Work

- Evaluate additional vision-language models.
- Compare accuracy and inference speed across different model sizes.
- Analyse incorrect predictions and common visual reasoning failures.
- Explore model performance under different inference configurations.
- Continue expanding the benchmark results and documentation.

---

**Project:** Vision-Language Model Benchmark – RealWorldQA  
**Evaluation Runtime:** Ollama  
**Dataset:** RealWorldQA (765 test samples)