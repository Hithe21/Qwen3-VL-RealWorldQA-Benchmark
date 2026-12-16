# SmolVLM2 2.2B RealWorldQA Benchmark

A local benchmarking experiment evaluating SmolVLM2 2.2B on the RealWorldQA visual question-answering dataset using Ollama.

## 1. Project Overview

This experiment evaluates the visual question-answering capabilities of SmolVLM2 2.2B using the RealWorldQA test dataset.

The objective is to assess how effectively this compact vision-language model understands real-world images, interprets visual information, and answers questions based on image content.

The model is evaluated locally through Ollama using the existing dataset, image mapping, prompt structure, and answer-scoring methodology used in the previous experiments.

The complete experiment evaluates all 765 samples from the RealWorldQA test split.

## 2. Project Objectives

- Evaluate SmolVLM2 2.2B on real-world visual question-answering tasks.
- Measure answer accuracy across all 765 test samples.
- Measure average inference time per sample.
- Record correct and incorrect predictions.
- Compare performance with previously evaluated Qwen3-VL and Gemma models.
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

The experiment uses the existing RealWorldQA question and image mapping prepared during the earlier Qwen3-VL experiments.

The same 765 image-question-answer samples are reused to maintain consistency across the evaluated models.

The dataset images are stored locally and referenced through the source CSV file.

## 5. Model Evaluated

### SmolVLM2 2.2B

| Attribute | Configuration |
|---|---|
| Model | SmolVLM2 2.2B Instruct |
| Ollama model identifier | `hf.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF:Q4_K_M` |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| Inference API | `/api/generate` |
| Temperature | 0 |
| Streaming | Disabled |

The model receives an image and its corresponding question through the Ollama generate API and produces a textual answer.

## 6. Benchmark Methodology

The benchmark follows a sequential image-question-answer evaluation process.

1. Load the existing RealWorldQA source CSV containing 765 samples.
2. Read each sample's image path, question, and ground-truth answer.
3. Encode the image in Base64 format.
4. Send the image and question to SmolVLM2 through the local Ollama API.
5. Record the model-generated response.
6. Compare the prediction with the ground-truth answer.
7. Measure inference time for each sample.
8. Save the results in JSONL checkpoint and result files.
9. Export the accumulated sample-level results into CSV format.

### Evaluation Configuration

- Dataset split: test
- Total samples: 765
- Temperature: 0
- Streaming: Disabled
- Inference timeout: 300 seconds
- Execution: Sequential inference
- Checkpointing: After each sample
- Result formats: CSV and JSONL
- Runtime: Local Ollama

### Answer Scoring

The benchmark uses the same rule-based answer-scoring approach as the Gemma 4 E4B experiment.

- **Multiple-choice answers:** Extracts the first A-D option letter from the model response and compares it with the ground truth.
- **Yes/No answers:** Extracts the first Yes/No response and compares it with the ground truth.
- **Other answers:** Uses normalized exact matching or answer-prefix matching after converting text to lowercase, removing punctuation, and normalizing whitespace.

Scoring method recorded in the results:

`normalized_exact_match_or_answer_prefix`

This is a rule-based evaluation method. It does not perform semantic similarity evaluation.

## 7. Completed Experiment: SmolVLM2 2.2B

The complete RealWorldQA test split was evaluated using SmolVLM2 2.2B.

### Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 765 |
| Correct predictions | 448 |
| Incorrect predictions | 317 |
| Failed inferences | 0 |
| Accuracy | 58.56% |
| Average inference time | 3.06 seconds |

**Accuracy calculation:**

Accuracy = (448 / 765) × 100 = 58.56%

All 765 samples completed successfully without failed inferences.

The experiment achieved an average inference time of 3.06 seconds per sample.

An incorrect-prediction category analysis has not yet been performed for this experiment.

## 8. Result Files

The benchmark outputs are stored in the `results/` directory.

Experiment folder:

`results/smolvlm2_2b_realworldqa/`

| File | Description |
|---|---|
| `benchmark_results.csv` | Sample-level benchmark results |
| `benchmark_results.jsonl` | Per-sample inference records |
| `benchmark_report.md` | Automatically generated experiment summary |
| `checkpoint.jsonl` | Local checkpoint records for recovery |

The CSV contains sample-level information, including dataset index, image path, question, ground-truth answer, model response, predicted answer, correctness, inference time, model identifier, and execution status.

The JSONL file preserves individual inference records.

The checkpoint file supports resuming interrupted benchmark execution and is retained locally rather than included in the published experiment results.

## 9. Checkpoint and Recovery Mechanism

The benchmark implementation includes checkpoint and resume functionality.

After each processed sample:

- The inference result is appended to the JSONL result file.
- Successful samples are recorded in the checkpoint file.
- The CSV results file is updated.
- Previously completed successful samples are skipped during a resumed execution.

This mechanism allows the benchmark to continue from the remaining samples if execution is interrupted.

The three-sample pilot run was also retained in the same experiment output, and the full benchmark resumed by skipping those completed samples.

## 10. Project Structure

The SmolVLM2 experiment follows the existing project organization.

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   ├── benchmark_report_8b.md
│   └── benchmark_report_smolvlm2_2b.md
│
├── results/
│   └── smolvlm2_2b_realworldqa/
│       ├── benchmark_results.csv
│       └── benchmark_results.jsonl
│
├── README.md
└── requirements.txt
```

The SmolVLM2 benchmark script is maintained separately in the local benchmarking workspace.

## 11. Reproducing the Benchmark

### Prerequisites

- Windows or another supported operating system.
- Python 3.10 or compatible version.
- Ollama installed and running.
- Sufficient system memory and hardware resources for the selected model.

### Install dependencies

```bash
pip install requests
```

### Download the model

```bash
ollama run hf.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF:Q4_K_M
```

### Run the benchmark

The experiment was executed using the local benchmark script:

```bash
python benchmark_smolvlm2_ollama.py
```

For a limited pilot run:

```bash
python benchmark_smolvlm2_ollama.py --limit 3
```

The benchmark uses the existing local RealWorldQA CSV and image files.

## 12. Limitations

- The scoring implementation uses rule-based answer matching rather than semantic evaluation.
- Free-text answers with equivalent meanings may be marked incorrect if their normalized text differs.
- Inference time depends on hardware utilization, model loading, system conditions, and runtime configuration.
- Results are specific to the selected model version, Q4_K_M quantization, Ollama runtime, and hardware environment.
- The experiment reuses the existing RealWorldQA question and image mapping. It is not an official benchmark reproduction.
- GPU and memory measurements were not collected as part of this experiment.
- Incorrect predictions have not yet been categorized.

## 13. Future Work

- Compare SmolVLM2 2.2B with Qwen3-VL and Gemma vision-language models.
- Analyse incorrect predictions and identify recurring visual reasoning challenges.
- Evaluate additional compact vision-language models.
- Compare accuracy and inference performance across model sizes.
- Consolidate all experiments into a comparative benchmark report.

## 14. References

- [SmolVLM2 Model Repository](https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF)
- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project Status:** SmolVLM2 2.2B full benchmark completed successfully. Multi-model comparison and documentation in progress.