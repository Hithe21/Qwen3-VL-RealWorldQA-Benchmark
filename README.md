# Vision-Language Model Benchmark: RealWorldQA

A local benchmarking project evaluating the visual question-answering (VQA) performance of Qwen3-VL and Gemma 4 models using Ollama and the RealWorldQA test dataset.

## 1. Project Overview

This project evaluates locally running vision-language models (VLMs) on real-world image-based questions. The experiments use the `xai-org/RealworldQA` dataset from Hugging Face, specifically its test split containing 765 samples.

The primary objectives are to:

- Evaluate VLM accuracy on real-world visual question-answering tasks.
- Compare different model sizes and architectures.
- Measure local inference performance.
- Analyse model predictions and identify visual reasoning limitations.
- Evaluate models using a consistent dataset and document the experimental configurations.

### Models Evaluated

| Model | Ollama Model Tag |
|---|---|
| Qwen3-VL 4B | `qwen3-vl:4b` |
| Qwen3-VL 8B | `qwen3-vl:8b-instruct-q4_K_M` |
| Gemma 4 12B | `gemma4:12b` |

All three experiments processed the same 765 RealWorldQA test samples.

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

The following table summarises the results obtained from the three local experiments.

| Metric | Qwen3-VL 4B | Qwen3-VL 8B | Gemma 4 12B |
|---|---:|---:|---:|
| Total samples | 765 | 765 | 765 |
| Successful inferences | 764 | 765 | 765 |
| Failed inferences | 1 | 0 | 0 |
| Correct answers | 521 | 537 | 490 |
| Incorrect answers | 243 | 228 | 275 |
| Accuracy | **68.19%** | **70.20%** | **64.05%** |
| Average inference time | 28.47 sec | 15.88 sec | 6.60 sec |

### Key Observations

- Qwen3-VL 8B achieved the highest measured accuracy at 70.20%.
- Qwen3-VL 4B achieved 68.19% accuracy.
- Gemma 4 12B achieved 64.05% accuracy and successfully processed all 765 samples.
- Gemma 4 12B recorded the lowest measured average inference time at 6.60 seconds per sample.
- Qwen3-VL 8B achieved approximately 2.01 percentage points higher accuracy than Qwen3-VL 4B.

These observations apply to the tested local configurations. Differences in model architecture, prompts, inference settings and evaluation implementations should be considered when interpreting the results. In particular, the inference times are measurements from individual runs, not controlled hardware-independent speed comparisons.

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
| Successful inferences | 764 |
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
| Parameters | 11.9B |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| Dataset | RealWorldQA |
| Split | `test` |
| Total samples | 765 |
| Successful inferences | 765 |
| Correct answers | 490 |
| Incorrect answers | 275 |
| Failed inferences | 0 |
| Accuracy | **64.05%** |
| Average inference time | **6.60 seconds** |
| Thinking | Disabled |
| Temperature | 0 |

## 5. Hardware and Software Environment

The experiments were conducted locally on the following laptop configuration:

| Component | Configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU |
| GPU Memory | Approximately 6 GB VRAM |
| CPU | Intel Core i5-12450HX |
| System RAM | Approximately 16 GB |
| Operating System | Windows |
| Python | 3.10.11 |
| Model Runtime | Ollama |

Inference performance may vary depending on GPU memory availability, model quantization, runtime configuration, context length and other system conditions.

## 6. Evaluation Methodology

The benchmark uses rule-based answer matching to compare model predictions against the dataset's expected answers.

The scoring approach includes:

- **Multiple-choice answers:** Compares the predicted answer prefix with the expected option.
- **Yes/No answers:** Compares the initial Yes or No response.
- **Other answers:** Uses normalized text matching, including lowercasing, punctuation handling and whitespace normalization.

The Gemma 4 experiment uses normalized exact matching or answer-prefix matching, depending on the answer type.

### Important Evaluation Limitations

- This is not semantic evaluation.
- Equivalent answers expressed using different wording may be marked incorrect.
- The experiments use local Ollama implementations rather than official evaluation pipelines.
- The model prompts and inference configurations should be considered when interpreting cross-model differences.
- Accuracy results should not be treated as official published model benchmark scores.

## 7. Repository Structure

```text
Qwen3-VL-RealWorldQA-Benchmark/
│
├── reports/
│   ├── benchmark_report_8b.md
│   ├── benchmark_report_4b.md
│   └── benchmark_report_gemma4_12b.md
│
├── results/
│   ├── qwen3vl_realworldqa_full.csv
│   ├── qwen3vl_realworldqa_full.jsonl
│   ├── qwen3vl_realworldqa_incorrect.csv
│   ├── qwen3vl_realworldqa_4b.csv
│   ├── qwen3vl_realworldqa_4b.jsonl
│   ├── gemma4_12b_realworldqa.csv
│   └── gemma4_12b_realworldqa.jsonl
│
├── scripts/
│   ├── benchmark_qwen_ollama.py
│   ├── benchmark_qwen_ollama_full.py
│   └── benchmark_gemma4_ollama.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 8. Installation and Setup

### 8.1 Clone the Repository

```powershell
git clone https://github.com/Hithe21/Qwen3-VL-RealWorldQA-Benchmark.git

cd Qwen3-VL-RealWorldQA-Benchmark
```

### 8.2 Install Python Dependencies

```powershell
pip install -r requirements.txt
```

### 8.3 Install Ollama

Download and install Ollama:

https://ollama.com/

Ensure that Ollama is running before starting an evaluation.

### 8.4 Download the Required Model

For Qwen3-VL 4B:

```powershell
ollama pull qwen3-vl:4b
```

For Qwen3-VL 8B:

```powershell
ollama pull qwen3-vl:8b-instruct-q4_K_M
```

For Gemma 4 12B:

```powershell
ollama pull gemma4:12b
```

The model being evaluated must be available locally in Ollama.

**Dataset requirement:** The benchmark scripts also require access to the RealWorldQA test dataset and its corresponding local images. The dataset images are not distributed through this repository.

## 9. Running the Benchmark

### Qwen3-VL 4B / Pilot

```powershell
python .\scripts\benchmark_qwen_ollama.py
```

### Qwen3-VL 8B / Full Benchmark

```powershell
python .\scripts\benchmark_qwen_ollama_full.py
```

### Gemma 4 12B

```powershell
python .\scripts\benchmark_gemma4_ollama.py
```

The full evaluation scripts support saving progress and resuming completed samples through checkpoint files.

Refer to the individual scripts and reports for their specific configuration and output details.

## 10. Results and Reports

The `results/` directory contains the structured predictions and evaluation outputs.

- **CSV files:** Per-sample predictions, expected answers and evaluation results.
- **JSONL files:** Detailed records and checkpoint data from benchmark execution.
- **Incorrect predictions CSV:** Incorrectly evaluated Qwen3-VL 8B samples for further analysis.

The `reports/` directory contains individual model reports documenting configurations, methodology, results and limitations.

| Model | Detailed Report |
|---|---|
| Qwen3-VL 8B | `reports/benchmark_report_8b.md` |
| Qwen3-VL 4B | `reports/benchmark_report_4b.md` |
| Gemma 4 12B | `reports/benchmark_report_gemma4_12b.md` |

## 11. Limitations

- Results depend on the selected model version, quantization and Ollama runtime.
- Rule-based scoring does not fully measure semantic correctness.
- Model prompts and inference configurations may differ between experiments.
- Inference times are hardware- and system-dependent.
- Dataset images are not included in the repository.
- These experiments are local evaluations, not official benchmark reproductions.
- Cross-model conclusions should be interpreted in the context of the experimental configurations.

## 12. Future Work

1. Review and analyse incorrect predictions across the evaluated models.
2. Investigate differences in visual reasoning and question-answering performance.
3. Explore additional VQA benchmarks and evaluation datasets.
4. Evaluate further vision-language models where hardware resources permit.
5. Improve evaluation consistency and investigate semantic answer scoring.
6. Consolidate the findings into a detailed comparative analysis.

## References

- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Qwen3-VL GitHub Repository](https://github.com/QwenLM/Qwen3-VL)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project Status:** Qwen3-VL 4B, Qwen3-VL 8B and Gemma 4 12B local RealWorldQA evaluations completed. Comparative analysis and further VQA experimentation are planned.