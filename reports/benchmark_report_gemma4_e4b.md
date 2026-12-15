# Gemma 4 E4B – RealWorldQA Benchmark

## 1. Project Overview

This experiment evaluates the visual question-answering performance of the Gemma 4 E4B vision-language model using the RealWorldQA benchmark dataset.

The model is evaluated locally through Ollama using the existing RealWorldQA question and image mapping from the benchmark project.

The objective is to assess how effectively Gemma 4 E4B understands real-world images, interprets visual information, and answers questions based on image content.

The experiment covers the complete RealWorldQA test split containing 765 samples.

## 2. Project Objectives

- Evaluate Gemma 4 E4B on real-world visual question-answering tasks.
- Measure answer accuracy across the complete RealWorldQA test dataset.
- Measure average inference time per sample.
- Compare Gemma 4 E4B performance with other evaluated vision-language models.
- Evaluate locally running models using available laptop hardware.
- Maintain benchmark records and detailed experiment reports.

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

The experiment uses the existing RealWorldQA question and image mapping from the benchmark project.

Each sample consists of an image, a question about the image, and its corresponding expected answer.

The dataset images are stored locally for evaluation and are not included in this repository.

## 5. Model Evaluated

### Gemma 4 E4B

| Attribute | Configuration |
|---|---|
| Model | Gemma 4 E4B |
| Ollama model tag | `gemma4:e4b` |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | test |
| Temperature | 0 |
| Thinking | Disabled |

The model receives an image and its corresponding question and generates a textual answer for evaluation.

## 6. Benchmark Methodology

The benchmark follows an image-question-answer evaluation process.

1. Load the RealWorldQA test split containing 765 samples.
2. Use the existing question and image mapping.
3. Provide the image and corresponding question to Gemma 4 E4B through Ollama.
4. Record the model-generated response.
5. Compare the prediction with the ground-truth answer.
6. Measure inference time for each sample.
7. Store the benchmark outputs in CSV and JSONL formats.

### Evaluation Configuration

- Dataset split: test
- Total samples: 765
- Model: `gemma4:e4b`
- Temperature: 0
- Thinking: Disabled
- Runtime: Ollama
- Result formats: CSV and JSONL

### Answer Scoring

The evaluation uses the following recorded scoring method:

`normalized_exact_match_or_answer_prefix`

This method evaluates model responses using normalized exact matching or answer-prefix matching.

It is a rule-based evaluation approach and does not perform semantic similarity evaluation.

## 7. Completed Experiment: Gemma 4 E4B

The complete RealWorldQA test split was evaluated using Gemma 4 E4B.

### Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 765 |
| Correct predictions | 417 |
| Incorrect predictions | 348 |
| Failed inferences | 0 |
| Accuracy | **54.51%** |
| Average inference time | **3.42 seconds** |

**Accuracy calculation:**

Accuracy = (417 / 765) × 100 = 54.51%

All 765 samples completed successfully.

### Performance Observation

Gemma 4 E4B achieved 54.51% accuracy across the complete test split.

The average inference time was 3.42 seconds per sample. This provides a baseline for comparing its inference performance with the other evaluated models.

A detailed incorrect-prediction category analysis has not been included in this report.

## 8. Result Files

The benchmark outputs are stored in:

`results/gemma4_e4b_realworldqa/`

| File | Description |
|---|---|
| `benchmark_results.csv` | Complete sample-level benchmark results |
| `benchmark_results.jsonl` | Per-sample benchmark records |

The experiment summary is maintained separately at:

`reports/benchmark_report_gemma4_e4b.md`

The CSV and JSONL files contain the recorded benchmark outputs for further analysis.

## 9. Checkpoint and Recovery Mechanism

The benchmark output directory contains a JSONL checkpoint generated during the experiment.

Checkpoint-based recovery can help preserve completed sample records if an execution is interrupted.

The original checkpoint is retained in the local benchmark workspace and is not included among the published result files in this repository.

## 10. Project Structure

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
├── .gitignore
├── README.md
└── requirements.txt
```

## 11. Reproducing the Benchmark

### Prerequisites

- Python 3.10 or compatible version.
- Ollama installed and running.
- Sufficient system memory and hardware resources for the selected model.
- Access to the RealWorldQA dataset.

### Install dependencies

```bash
pip install -r requirements.txt
```

### Download the model

```bash
ollama pull gemma4:e4b
```

### Start Ollama

Ensure the Ollama service is running locally.

### Run the benchmark

The exact Gemma 4 E4B benchmark execution script and command should be confirmed from the original local workspace before attempting reproduction.

The experiment used the existing RealWorldQA question and image mapping.

## 12. Limitations

- The scoring implementation uses rule-based answer matching rather than semantic evaluation.
- Free-text answers with equivalent meanings may be marked incorrect if their normalized text differs.
- Inference time depends on hardware utilization, model loading, system conditions, and runtime configuration.
- Results are specific to the selected model, Ollama runtime, and hardware configuration.
- The experiment is a local Ollama-based evaluation and is not an official reproduction of the original benchmark evaluation pipeline.
- Incorrect predictions have not yet been categorized in a separate detailed error analysis.

## 13. Future Work

- Evaluate additional vision-language models using the same dataset.
- Compare Gemma 4 E4B with Gemma 4 12B and Qwen3-VL models.
- Analyse incorrect predictions and identify recurring visual reasoning challenges.
- Compare accuracy and inference speed across different model sizes.
- Evaluate memory usage and hardware utilization.
- Consolidate all experiments into a comparative benchmark report.

## 14. References

- [Gemma Models - Google](https://ai.google.dev/gemma)
- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project Status:** Gemma 4 E4B full benchmark completed. Documentation and multi-model comparison in progress.