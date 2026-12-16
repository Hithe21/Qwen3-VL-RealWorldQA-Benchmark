# Qwen3-VL 2B RealWorldQA Benchmark

A local benchmarking experiment evaluating Qwen3-VL 2B on the RealWorldQA visual question-answering dataset using Ollama.

## 1. Project Overview

This experiment evaluates the visual question-answering capabilities of Qwen3-VL 2B using the RealWorldQA test dataset.

The objective is to assess how effectively this compact vision-language model understands real-world images, interprets visual information, and answers questions based on image content.

The model is evaluated locally through Ollama using the same dataset, image-question mapping, prompt structure, and answer-scoring methodology used in the previous experiments.

The complete experiment evaluates all 765 samples from the RealWorldQA test split.

## 2. Project Objectives

- Evaluate Qwen3-VL 2B on real-world visual question-answering tasks.
- Measure answer accuracy across all 765 test samples.
- Measure average inference time per sample.
- Record correct and incorrect predictions.
- Compare performance with previously evaluated Qwen3-VL, Gemma, and SmolVLM2 models.
- Evaluate a compact vision-language model on locally available laptop hardware.
- Maintain reproducible benchmark records and experiment documentation.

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
| Requests | Ollama API communication |
| Hugging Face Datasets | Dataset loading |
| Base64 | Image encoding |
| CSV and JSON | Result storage and processing |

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

The experiment uses the RealWorldQA test split containing 765 image-question-answer samples.

The dataset images are loaded and processed locally during benchmark execution. Each image is converted to JPEG format and stored in the experiment's image directory.

## 5. Model Evaluated

### Qwen3-VL 2B

| Attribute | Configuration |
|---|---|
| Model | Qwen3-VL 2B |
| Ollama model identifier | `qwen3-vl:2b` |
| Runtime | Ollama |
| Inference API | `/api/chat` |
| Temperature | 0 |
| Streaming | Disabled |
| Execution | Sequential |

The model receives an image and its corresponding question through the Ollama chat API and generates a textual response.

## 6. Benchmark Methodology

The benchmark follows a sequential image-question-answer evaluation process.

1. Load the RealWorldQA test split containing 765 samples.
2. Read each sample's image, question, and ground-truth answer.
3. Convert the image into JPEG format and store it locally.
4. Encode the image in Base64 format.
5. Send the image and question to Qwen3-VL 2B through the local Ollama chat API.
6. Record the model-generated response.
7. Compare the prediction with the ground-truth answer.
8. Measure inference time for each sample.
9. Save the results in JSONL checkpoint and CSV result files.

### Evaluation Configuration

- Dataset split: test
- Total samples: 765
- Temperature: 0
- Streaming: Disabled
- Inference timeout: 600 seconds
- Execution: Sequential inference
- Checkpointing: After each sample
- Result formats: CSV and JSONL
- Runtime: Local Ollama

### Answer Scoring

The benchmark uses the same rule-based answer-scoring approach used in the previous experiments.

- **Multiple-choice answers:** Extracts the first A-D option letter from the model response and compares it with the ground truth.
- **Yes/No answers:** Extracts the first Yes/No response and compares it with the ground truth.
- **Other answers:** Uses normalized exact matching after converting text to lowercase, removing punctuation, and normalizing whitespace.

Scoring method recorded in the results:

`normalized_exact_match_or_answer_prefix`

This is a rule-based evaluation method. It does not perform semantic similarity evaluation.

## 7. Completed Experiment: Qwen3-VL 2B

The complete RealWorldQA test split was evaluated using Qwen3-VL 2B.

### Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 765 |
| Correct predictions | 443 |
| Incorrect predictions | 322 |
| Failed inferences | 0 |
| Accuracy | 57.91% |
| Average inference time | 6.75 seconds |

**Accuracy calculation:**

Accuracy = (443 / 765) × 100 = 57.91%

All 765 samples completed successfully without failed inferences.

The experiment achieved an average inference time of 6.75 seconds per sample.

An incorrect-prediction category analysis has not yet been performed for this experiment.

## 8. Result Files

The benchmark outputs are stored in the `VLM_Benchmark/results/` directory.

| File or Directory | Description |
|---|---|
| `qwen3vl_2b_realworldqa.csv` | Sample-level benchmark results |
| `qwen3vl_2b_realworldqa.jsonl` | Per-sample inference records and checkpoint data |
| `qwen3vl_2b_realworldqa_images/` | Locally processed dataset images |

The CSV contains sample-level information, including dataset index, image path, question, ground-truth answer, model response, correctness, inference time, model identifier, and execution status.

The JSONL file preserves individual inference records and supports recovery of interrupted benchmark execution.

## 9. Checkpoint and Recovery Mechanism

The benchmark implementation includes checkpoint and resume functionality.

After each processed sample:

- The inference result is appended to the JSONL checkpoint file.
- Successful samples are recorded with their execution status.
- The CSV results file is updated.
- Previously completed successful samples are skipped during a resumed execution.

This mechanism allows the benchmark to continue from the remaining samples if execution is interrupted.

The three-sample pilot run was retained in the same experiment output. The full benchmark continued by skipping those three previously completed successful samples.

## 10. Project Structure

The Qwen3-VL 2B experiment follows the existing project organization.

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   └── benchmark_report_qwen3vl_2b.md
│
├── scripts/
│   └── benchmark_qwen2b_ollama.py
│
└── README.md

VLM_Benchmark/
│
└── results/
    ├── qwen3vl_2b_realworldqa.csv
    ├── qwen3vl_2b_realworldqa.jsonl
    └── qwen3vl_2b_realworldqa_images/
```

The benchmark script is maintained in the repository's `scripts/` directory, while the generated experiment results are stored in the local VLM_Benchmark workspace.

## 11. Reproducing the Benchmark

### Prerequisites

- Windows or another supported operating system.
- Python 3.10 or compatible version.
- Ollama installed and running.
- Sufficient system memory and hardware resources for the selected model.

### Install dependencies

```bash
pip install requests datasets
```

### Download the model

```bash
ollama pull qwen3-vl:2b
```

### Run the benchmark

```bash
python scripts/benchmark_qwen2b_ollama.py
```

For a limited pilot run:

```bash
python scripts/benchmark_qwen2b_ollama.py --limit 3
```

The benchmark loads the RealWorldQA test split directly from Hugging Face Datasets and saves its results in the configured local results directory.

## 12. Limitations

- The scoring implementation uses rule-based answer matching rather than semantic evaluation.
- Free-text answers with equivalent meanings may be marked incorrect if their normalized text differs.
- Inference time depends on hardware utilization, model loading, system conditions, and runtime configuration.
- Results are specific to the selected model version, Ollama runtime, and hardware environment.
- The experiment uses the RealWorldQA test split locally. It is not an official benchmark reproduction.
- GPU and memory measurements were not collected as part of this experiment.
- Incorrect predictions have not yet been categorized.

## 13. Future Work

- Compare Qwen3-VL 2B with Qwen3-VL 4B and 8B, Gemma 4, and SmolVLM2.
- Analyse incorrect predictions and identify recurring visual reasoning challenges.
- Evaluate additional compact vision-language models.
- Compare accuracy and inference performance across model sizes.
- Consolidate all experiments into a comparative benchmark report.

## 14. References

- [Qwen3-VL Model Repository](https://huggingface.co/Qwen)
- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project Status:** Qwen3-VL 2B full benchmark completed successfully. Multi-model comparison and documentation in progress.