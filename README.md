# Vision-Language Model Benchmark: RealWorldQA

A local benchmarking project evaluating the visual question-answering performance of Qwen3-VL, Gemma 4, and SmolVLM2 models using Ollama and the RealWorldQA test dataset.

## 1. Project Overview

This project evaluates locally running Vision-Language Models (VLMs) on real-world image-based questions using the `xai-org/RealworldQA` dataset from Hugging Face.

The experiments use the test split containing 765 image-question-answer samples.

The primary objectives are to:

- Evaluate VLM accuracy on real-world visual question-answering tasks.
- Compare different model architectures and parameter sizes.
- Measure local inference performance.
- Compare local results with published benchmark results where comparable reference figures are available.
- Analyse model predictions and identify visual reasoning limitations.
- Maintain reproducible benchmark records and experiment documentation.

### Models Evaluated

| Model | Ollama Model Tag |
|---|---|
| Qwen3-VL 2B | `qwen3-vl:2b` |
| Qwen3-VL 4B | `qwen3-vl:4b` |
| Qwen3-VL 8B | `qwen3-vl:8b-instruct-q4_K_M` |
| Gemma 4 12B | `gemma4:12b` |
| Gemma 4 E4B | `gemma4:e4b` |
| SmolVLM2 2.2B | `hf.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF:Q4_K_M` |

All six experiments processed the complete 765-sample RealWorldQA test split. The Qwen3-VL 4B experiment had one failed inference; the other five experiments completed all samples successfully.

**Important:** These are local Ollama-based evaluations using the Hugging Face dataset. They are not official reproductions of the benchmark evaluation pipelines used in the respective model research papers.

## 2. Benchmark Dataset

| Parameter | Details |
|---|---|
| Dataset | RealWorldQA |
| Hugging Face repository | `xai-org/RealworldQA` |
| Split | `test` |
| Total samples | 765 |
| Task | Visual Question Answering |
| Input | Image and question |
| Runtime | Ollama |

Dataset reference: https://huggingface.co/datasets/xai-org/RealworldQA

The dataset images are stored locally for evaluation and are not included in this repository.

## 3. Overall Benchmark Results

The following table summarises the results obtained from all six local experiments.

| Metric | Qwen3-VL 2B | Qwen3-VL 4B | Qwen3-VL 8B | Gemma 4 12B | Gemma 4 E4B | SmolVLM2 2.2B |
|---|---:|---:|---:|---:|---:|---:|
| Total samples | 765 | 765 | 765 | 765 | 765 | 765 |
| Successful inferences | 765 | 764 | 765 | 765 | 765 | 765 |
| Failed inferences | 0 | 1 | 0 | 0 | 0 | 0 |
| Correct answers | 443 | 521 | 537 | 490 | 417 | 448 |
| Incorrect answers | 322 | 243 | 228 | 275 | 348 | 317 |
| Accuracy | **57.91%** | **68.19%** | **70.20%** | **64.05%** | **54.51%** | **58.56%** |
| Average inference time | 6.75 sec | 28.47 sec | 15.88 sec | 6.60 sec | 3.42 sec | 3.06 sec |

### Key Observations

- Qwen3-VL 8B achieved the highest measured local accuracy at 70.20%.
- Qwen3-VL 4B followed with 68.19%.
- Gemma 4 12B achieved 64.05%.
- SmolVLM2 2.2B achieved 58.56%.
- Qwen3-VL 2B achieved 57.91%.
- Gemma 4 E4B achieved 54.51%.
- SmolVLM2 2.2B recorded the lowest average inference time at 3.06 seconds per sample.
- Qwen3-VL 2B completed all 765 samples successfully with an average inference time of 6.75 seconds.

These observations apply to the tested local configurations. Differences in model architecture, prompts, inference settings and evaluation implementations should be considered when interpreting the results.

## 4. Published Benchmark Reference Comparison

To put our local results into perspective, we compared them with publicly reported RealWorldQA benchmark results from model technical reports, model comparison tables, and benchmark databases.

The comparison includes all six models evaluated in this project. Where a published RealWorldQA reference figure was available, it is included alongside our local Ollama measurement.

| Model | Published RealWorldQA Accuracy | Local Accuracy | Difference |
|---|---:|---:|---:|
| Qwen3-VL 2B Instruct | 63.90% | 57.91% | -5.99 percentage points |
| Qwen3-VL 4B Instruct | 70.90% | 68.19% | -2.71 percentage points |
| Qwen3-VL 8B Instruct | 71.50% | 70.20% | -1.30 percentage points |
| Gemma 4 12B | 76.90%* | 64.05% | -12.85 percentage points |
| Gemma 4 E4B | 64.30%* | 54.51% | -9.79 percentage points |
| SmolVLM2 2.2B | 58.30%* | 58.56% | +0.26 percentage points |

### Analysis

- Qwen3-VL 8B achieved the closest result to its published reference, with a difference of just 1.30 percentage points.
- Qwen3-VL 4B was also close to its published result, with a difference of 2.71 percentage points.
- Qwen3-VL 2B showed a larger difference of 5.99 percentage points.
- Gemma 4 12B recorded a 12.85 percentage-point difference against its third-party reference score.
- Gemma 4 E4B recorded a 9.79 percentage-point difference against its third-party reference score.
- SmolVLM2 2.2B achieved a local score 0.26 percentage points higher than its published comparison figure.

**Important comparison note:** The published figures are reference values, not results reproduced under our exact local setup. Our experiments used Ollama and a local evaluation workflow over 765 test samples, with rule-based answer matching. Differences in model packaging, quantization, prompts, inference settings, and evaluation methodology can affect the results. These differences should therefore be interpreted as reference comparisons rather than exact reproductions.

\* The Gemma 4 and SmolVLM2 reference figures are third-party reported benchmark values. They are not presented as official scores published by the respective model developers. The Qwen3-VL figures are taken from its technical report under the Instruct configuration.

### Reference Sources

1. Qwen3-VL Technical Report: https://arxiv.org/abs/2511.21631
2. RealWorldQA benchmark scores – Fu Index: https://fu.furukama.com/benchmark/?id=realworldqa
3. Gemma 4 12B benchmark details: https://fu.furukama.com/model/?model=gemma-4-12b
4. Gemma 4 E4B benchmark details: https://fu.furukama.com/model/?model=gemma-4-e4b-it
5. SmolVLM2 RealWorldQA comparison – Penguin-VL model report: https://huggingface.co/tencent/Penguin-VL-2B

## 5. Individual Model Results

### 5.1 Qwen3-VL 2B

| Parameter | Configuration |
|---|---|
| Model | Qwen3-VL 2B Instruct |
| Ollama tag | `qwen3-vl:2b` |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 443 |
| Incorrect answers | 322 |
| Failed inferences | 0 |
| Accuracy | **57.91%** |
| Average inference time | **6.75 seconds** |

Detailed results:

- Report: `reports/benchmark_report_qwen3vl_2b.md`
- CSV: `results/qwen3vl_2b_realworldqa/qwen3vl_2b_realworldqa.csv`
- JSONL: `results/qwen3vl_2b_realworldqa/qwen3vl_2b_realworldqa.jsonl`

All 765 samples completed successfully.

### 5.2 Qwen3-VL 8B

| Parameter | Configuration |
|---|---|
| Model | Qwen3-VL 8B Instruct |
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

Detailed report: `reports/benchmark_report_8b.md`

### 5.3 Qwen3-VL 4B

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

Detailed report: `reports/benchmark_report_4b.md`

### 5.4 Gemma 4 12B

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

Detailed report: `reports/benchmark_report_gemma4_12b.md`

### 5.5 Gemma 4 E4B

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

Detailed report: `reports/benchmark_report_gemma4_e4b.md`

### 5.6 SmolVLM2 2.2B

| Parameter | Configuration |
|---|---|
| Model | SmolVLM2 2.2B Instruct |
| Ollama model identifier | `hf.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF:Q4_K_M` |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Correct answers | 448 |
| Incorrect answers | 317 |
| Failed inferences | 0 |
| Accuracy | **58.56%** |
| Average inference time | **3.06 seconds** |

Detailed results:

- Report: `reports/benchmark_report_smolvlm2_2b.md`
- CSV: `results/smolvlm2_2b_realworldqa/benchmark_results.csv`
- JSONL: `results/smolvlm2_2b_realworldqa/benchmark_results.jsonl`

## 6. Evaluation Methodology

The benchmark follows a sequential image-question-answer evaluation process:

1. Load the RealWorldQA test split containing 765 samples.
2. Extract and save each sample image locally.
3. Encode the image in Base64 format.
4. Send the image and question to the locally running VLM through the Ollama API.
5. Record the model-generated response.
6. Compare the prediction with the ground-truth answer.
7. Measure inference time for each sample.
8. Save results in JSONL checkpoint and CSV formats.

### Evaluation Configuration

- Dataset split: `test`
- Total samples: 765
- Temperature: 0 for the documented benchmark configurations
- Streaming: Disabled
- Execution: Sequential inference
- Checkpointing: After each sample
- Result formats: CSV and JSONL
- Runtime: Local Ollama

### Answer Scoring

The project uses the following rule-based answer-scoring approach:

- **Multiple-choice answers:** Checks whether the initial answer letter matches the expected A-D answer.
- **Yes/No answers:** Checks whether the initial Yes/No response matches the ground truth.
- **Other answers:** Uses normalized exact matching or answer-prefix matching after converting text to lowercase, removing punctuation and normalizing whitespace.

Scoring method:

`normalized_exact_match_or_answer_prefix`

This is a rule-based evaluation method and does not perform semantic similarity evaluation.

Model-specific benchmark scripts and implementations may differ.

## 7. Hardware and Software Environment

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
| Development environment | Visual Studio Code |
| Runtime | Ollama |
| HTTP communication | Requests |
| Dataset loading | Hugging Face Datasets |
| Result storage | CSV and JSONL |

## 8. Result Files

The benchmark outputs are organized under the `results/` directory.

| Experiment | Result directory |
|---|---|
| Qwen3-VL 2B | `results/qwen3vl_2b_realworldqa/` |
| Gemma 4 12B | `results/gemma4_12b_realworldqa/` |
| Gemma 4 E4B | `results/gemma4_e4b_realworldqa/` |
| SmolVLM2 2.2B | `results/smolvlm2_2b_realworldqa/` |

The Qwen3-VL 4B and 8B results are maintained in the existing root-level benchmark result files.

CSV files contain sample-level predictions, ground-truth answers, correctness, inference times, model identifiers and execution status.

JSONL files preserve individual inference records.

Local checkpoint files and downloaded dataset images are not intended for publication.

## 9. Checkpoint and Recovery Mechanism

The benchmark implementations include checkpoint and recovery functionality.

Depending on the experiment script:

- Results are appended to JSONL files.
- Successful sample indexes are recorded.
- CSV files are updated with accumulated results.
- Previously completed samples can be skipped when resuming an interrupted benchmark.

This allows experiments to continue without unnecessarily repeating all completed inferences.

## 10. Repository Structure

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   ├── benchmark_report_4b.md
│   ├── benchmark_report_8b.md
│   ├── benchmark_report_gemma4_12b.md
│   ├── benchmark_report_gemma4_e4b.md
│   ├── benchmark_report_smolvlm2_2b.md
│   └── benchmark_report_qwen3vl_2b.md
│
├── results/
│   ├── qwen3vl_2b_realworldqa/
│   │   ├── qwen3vl_2b_realworldqa.csv
│   │   └── qwen3vl_2b_realworldqa.jsonl
│   │
│   ├── gemma4_12b_realworldqa/
│   ├── gemma4_e4b_realworldqa/
│   └── smolvlm2_2b_realworldqa/
│
├── scripts/
│
├── README.md
├── .gitignore
└── requirements.txt
```

The project also maintains local benchmark scripts and additional experiment outputs outside the published result directories.

## 11. Limitations

- The scoring implementation uses rule-based answer matching rather than semantic evaluation.
- Free-text answers with equivalent meanings may be marked incorrect if their normalized text differs.
- Published paper scores and local results may use different evaluation pipelines.
- Inference time depends on hardware utilization, model loading, quantization and runtime conditions.
- Model-specific evaluation scripts and configurations may differ.
- GPU and memory measurements were not collected consistently across all experiments.
- The experiments are local evaluations and are not official benchmark reproductions.

## 12. Future Work

- Evaluate additional vision-language models.
- Analyse incorrect predictions and recurring visual reasoning failures.
- Compare accuracy and inference speed across different model sizes.
- Investigate differences between local and published Qwen3-VL benchmark results.
- Explore improved prompts and answer-scoring methods.
- Evaluate models on additional real-world scenarios such as road anomalies and object detection.
- Consolidate all experiments into a comparative benchmark analysis.

## 13. References

1. Qwen3-VL Technical Report: https://arxiv.org/abs/2511.21631
2. Qwen3-VL Model Repository: https://huggingface.co/Qwen
3. RealWorldQA Dataset: https://huggingface.co/datasets/xai-org/RealworldQA
4. RealWorldQA Benchmark Scores – Fu Index: https://fu.furukama.com/benchmark/?id=realworldqa
5. Gemma 4 12B Benchmark Details: https://fu.furukama.com/model/?model=gemma-4-12b
6. Gemma 4 E4B Benchmark Details: https://fu.furukama.com/model/?model=gemma-4-e4b-it
7. SmolVLM2 Comparison Reference – Penguin-VL: https://huggingface.co/tencent/Penguin-VL-2B
8. SmolVLM2 Model Repository: https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF
9. Ollama Documentation: https://docs.ollama.com/
10. Hugging Face Datasets Documentation: https://huggingface.co/docs/datasets

---

**Project Status:** Six local model experiments completed on the full RealWorldQA test split. Published benchmark reference comparisons and multi-model analysis are included. Further evaluation and documentation are in progress.