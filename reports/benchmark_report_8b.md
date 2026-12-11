# Qwen3-VL RealWorldQA Benchmark

A local benchmarking project evaluating Qwen3-VL Vision-Language Models (VLMs) on the RealWorldQA dataset using Ollama.

## 1. Project Overview

This project evaluates the visual question-answering capabilities of Qwen3-VL models using the RealWorldQA benchmark dataset.

The objective is to assess how effectively different model sizes understand real-world images, interpret visual information, and answer questions based on image content.

The models are evaluated locally through Ollama, with a consistent dataset, prompt structure, inference configuration, and answer-scoring methodology.

The initial completed experiment evaluates the Qwen3-VL 8B model across the complete test split of RealWorldQA.

Further experiments will evaluate smaller and alternative vision-language models using the same benchmarking methodology.

## 2. Project Objectives

- Evaluate Qwen3-VL models on real-world visual question-answering tasks.
- Measure answer accuracy across the complete RealWorldQA test dataset.
- Measure average inference time per sample.
- Analyse incorrect predictions and identify recurring visual reasoning challenges.
- Compare model performance across different parameter sizes.
- Evaluate locally running models using available laptop hardware.
- Maintain reproducible benchmark records and detailed experiment reports.

## 3. Hardware and Software Environment

### Hardware

| Component | Configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU |
| GPU VRAM | Approximately 6 GB |
| CPU | 12th Gen Intel Core i5-12450HX |
| CPU Cores | 12 |
| System RAM | Approximately 16 GB |
| Operating System | Windows 11 |

### Software

| Component | Configuration |
|---|---|
| Python | 3.10.11 |
| VS Code | Development environment |
| Ollama | Local model inference |
| PyTorch | 2.11.0+cu128 |
| Hugging Face Datasets | Dataset loading |
| Requests | Ollama API communication |
| Pillow | Image processing |

## 4. Dataset Information

**Dataset:** RealWorldQA

**Source:** [xai-org/RealworldQA - Hugging Face](https://huggingface.co/datasets/xai-org/RealworldQA)

| Attribute | Value |
|---|---|
| Dataset | RealWorldQA |
| Repository | xai-org/RealworldQA |
| Split | test |
| Total samples | 765 |
| Input | Image and question |
| Expected output | Ground-truth answer |

The dataset was loaded using the Hugging Face Datasets library.

The test split contains 765 image-question-answer samples. Each sample consists of an image, a question about the image, and its corresponding ground-truth answer.

The dataset images were extracted and stored locally during benchmark execution.

## 5. Model Evaluated

### Qwen3-VL 8B

| Attribute | Configuration |
|---|---|
| Model | Qwen3-VL 8B Instruct |
| Ollama model tag | `qwen3-vl:8b-instruct-q4_K_M` |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| Inference API | `/api/chat` |
| Temperature | 0 |
| Streaming | Disabled |

The model receives an image and its corresponding question through the Ollama chat API and generates a textual answer.

## 6. Benchmark Methodology

The benchmark follows a sequential image-question-answer evaluation process.

1. Load the RealWorldQA test split containing 765 samples.
2. Extract and save each sample image locally.
3. Encode the image in Base64 format.
4. Send the image and question to the locally running Qwen3-VL model through the Ollama API.
5. Record the model-generated response.
6. Compare the prediction with the ground-truth answer.
7. Measure inference time for each sample.
8. Save the result immediately to a JSONL checkpoint and update the CSV results file.

### Evaluation Configuration

- Dataset split: test
- Total samples: 765
- Temperature: 0
- Streaming: Disabled
- Inference timeout: 600 seconds
- Execution: Sequential inference
- Checkpointing: After every sample
- Result formats: CSV and JSONL

### Answer Scoring

The benchmark uses the following answer-matching strategy:

- **Multiple-choice answers:** Checks whether the model's initial answer letter matches the expected A-D answer.
- **Yes/No answers:** Checks whether the initial Yes/No response matches the ground truth.
- **Other answers:** Uses normalized exact matching after converting text to lowercase, removing punctuation, and normalizing whitespace.

Scoring method recorded in the results:

`normalized_exact_match_or_answer_prefix`

This is a rule-based evaluation method. It does not perform semantic similarity evaluation.

## 7. Completed Experiment: Qwen3-VL 8B

The complete RealWorldQA test split was evaluated using Qwen3-VL 8B.

### Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 765 |
| Correct predictions | 537 |
| Incorrect predictions | 228 |
| Failed inferences | 0 |
| Accuracy | 70.2% |
| Average inference time | 15.88 seconds |

**Accuracy calculation:**

Accuracy = (537 / 765) × 100 = 70.2%

All 765 samples completed successfully.

### Incorrect Prediction Analysis

The 228 incorrect predictions were further examined to identify recurring error patterns.

| Error Category | Count |
|---|---:|
| Object Counting | 95 |
| Direction Understanding | 65 |
| Yes/No or Scene Understanding | 44 |
| Other | 13 |
| Road Scene Understanding | 8 |
| Spatial Understanding | 2 |
| Object Comparison | 1 |
| **Total** | **228** |

Object counting and direction understanding accounted for the largest portions of the observed incorrect predictions.

These categories represent an analysis of the incorrect samples, not official dataset-provided error labels.

## 8. Result Files

The benchmark outputs are stored in the `results/` directory.

| File | Description |
|---|---|
| `qwen3vl_realworldqa_full.csv` | Complete sample-level benchmark results |
| `qwen3vl_realworldqa_full.jsonl` | Per-sample checkpoint records |
| `qwen3vl_realworldqa_incorrect.csv` | Incorrect prediction records |

The CSV contains sample-level information, including the question, ground-truth answer, model response, correctness, inference time, model identifier, status, and timestamp.

The JSONL file preserves individual checkpoint records, allowing benchmark execution to resume after an interruption.

Downloaded dataset images are excluded from Git tracking.

## 9. Checkpoint and Recovery Mechanism

The full benchmark implementation includes checkpoint and resume functionality.

After each sample:

- The result is appended to the JSONL checkpoint.
- The file is flushed and synchronized to disk.
- The CSV results are updated.
- Successful sample indexes are recorded.

If execution is interrupted, the benchmark can identify previously completed successful samples and skip them during a resumed run.

This mechanism was used when the original 8B benchmark execution was interrupted and subsequently resumed.

## 10. Project Structure

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   └── benchmark_report_8b.md
│
├── results/
│   ├── qwen3vl_realworldqa_full.csv
│   ├── qwen3vl_realworldqa_full.jsonl
│   └── qwen3vl_realworldqa_incorrect.csv
│
├── scripts/
│   ├── benchmark_qwen_ollama.py
│   ├── benchmark_qwen_ollama_full.py
│   └── benchmark_ollama.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

The reusable benchmark script and additional experiment outputs will be added as the project progresses.

## 11. Reproducing the Benchmark

### Prerequisites

- Windows or another supported operating system.
- Python 3.10 or compatible version.
- Ollama installed and running.
- Sufficient system memory and hardware resources for the selected model.

### Install dependencies

```bash
pip install -r requirements.txt
```

### Download the model

```bash
ollama pull qwen3-vl:8b-instruct-q4_K_M
```

### Start Ollama

Ensure the Ollama service is running locally.

### Run the benchmark

The original full 8B benchmark implementation is:

```bash
python scripts/benchmark_qwen_ollama_full.py
```

For a limited pilot run:

```bash
python scripts/benchmark_qwen_ollama_full.py --limit 5
```

The benchmark loads the RealWorldQA dataset from Hugging Face when required.

## 12. Limitations

- The scoring implementation uses rule-based answer matching rather than semantic evaluation.
- Free-text answers with equivalent meanings may be marked incorrect if their normalized text differs.
- Inference time depends on hardware utilization, model loading, system conditions, and runtime configuration.
- Results are specific to the selected model tag, quantization, Ollama runtime, and hardware environment.
- This project is an Ollama-based adaptation using the Hugging Face RealWorldQA test split. It is not a claim of reproducing the official OpenCompass or vLLM evaluation pipeline.
- GPU and memory measurements should be interpreted in the context of the local laptop configuration.

## 13. Future Work

- Evaluate Qwen3-VL 4B using the same benchmarking methodology.
- Compare 4B and 8B accuracy and inference performance.
- Analyse model-specific incorrect predictions.
- Evaluate Gemma vision-language models using a consistent evaluation protocol where compatible.
- Compare accuracy, inference time, memory usage, and visual reasoning performance.
- Consolidate all experiments into a comparative benchmark report.

## 14. References

- [Qwen3-VL GitHub Repository](https://github.com/QwenLM/Qwen3-VL)
- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project Status:** Qwen3-VL 8B full benchmark completed. Documentation and multi-model comparison in progress.
