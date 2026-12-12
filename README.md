# Qwen3-VL RealWorldQA Benchmark

A local benchmarking project evaluating the visual question-answering performance of Qwen3-VL models using Ollama and the RealWorldQA test dataset.

## Project Overview

This project evaluates a locally running vision-language model (VLM) on image-based reasoning questions. The benchmark uses the Hugging Face RealWorldQA test split and the Ollama API for model inference.

The first completed experiment evaluates:

- **Model:** Qwen3-VL 8B
- **Ollama model tag:** `qwen3-vl:8b-instruct-q4_K_M`
- **Dataset:** `xai-org/RealworldQA`
- **Split:** `test`
- **Total samples:** 765

This is an Ollama-based adaptation using the Hugging Face dataset. It is not a reproduction of the official OpenCompass or vLLM evaluation pipeline.

## 8B Benchmark Results

| Metric | Result |
|---|---:|
| Total samples | 765 |
| Successful inferences | 765 |
| Correct predictions | 537 |
| Incorrect predictions | 228 |
| Failed inferences | 0 |
| Accuracy | **70.2%** |
| Average inference time | **15.88 seconds** |

## Hardware and Software

The benchmark was run locally on a Windows laptop with:

- NVIDIA GeForce RTX 4050 Laptop GPU (6 GB VRAM)
- Intel Core i5-12450HX processor
- Approximately 16 GB system RAM
- Python 3.10.11
- Ollama
- Qwen3-VL 8B quantized model (`Q4_K_M`)

Inference performance depends on hardware, model configuration, memory availability and system conditions.

## Repository Structure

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
│   └── benchmark_qwen_ollama_full.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Hithe21/Qwen3-VL-RealWorldQA-Benchmark.git
cd Qwen3-VL-RealWorldQA-Benchmark
```

### 2. Install Python dependencies

```powershell
pip install -r requirements.txt
```

### 3. Install and start Ollama

Install Ollama from:

https://ollama.com/

Pull the model:

```powershell
ollama pull qwen3-vl:8b-instruct-q4_K_M
```

Ensure Ollama is running before starting the benchmark.

## Running the Benchmark

Run the 20-sample pilot:

```powershell
python .\scripts\benchmark_qwen_ollama.py
```

Run the full benchmark:

```powershell
python .\scripts\benchmark_qwen_ollama_full.py
```

The full benchmark script supports checkpointing and resuming completed samples. It saves results during execution.

## Evaluation Method

The benchmark uses rule-based answer matching:

- Multiple-choice answers (A–D): compares the predicted answer prefix.
- Yes/No answers: compares the initial Yes or No response.
- Other answers: uses normalized exact text matching after lowercasing, punctuation removal and whitespace normalization.

This is not semantic evaluation. Equivalent free-text answers may be marked incorrect if their normalized text differs.

## Results and Analysis

The `results/` directory contains:

- **Full CSV:** structured benchmark predictions and metrics for each sample.
- **JSONL checkpoint:** records saved incrementally during inference.
- **Incorrect predictions CSV:** the 228 incorrectly evaluated samples for further analysis.

The detailed methodology, hardware information, results, error-category analysis, limitations and references are documented in:

`reports/benchmark_report_8b.md`

## Limitations

- Results are specific to the selected model tag, quantization and Ollama runtime.
- Rule-based scoring does not measure semantic equivalence.
- Inference time varies with hardware utilization and system conditions.
- Dataset images are not included in this repository.
- This implementation should not be interpreted as an official benchmark reproduction.

## Planned Work

1. Evaluate Qwen3-VL 4B using a comparable evaluation protocol.
2. Compare 4B and 8B accuracy and inference performance.
3. Evaluate selected Gemma vision-language models.
4. Analyse incorrect predictions and visual reasoning limitations.
5. Consolidate the experiments into a comparative report.

## References

- [Qwen3-VL GitHub Repository](https://github.com/QwenLM/Qwen3-VL)
- [RealWorldQA Dataset](https://huggingface.co/datasets/xai-org/RealworldQA)
- [Ollama Documentation](https://docs.ollama.com/)
- [Hugging Face Datasets Documentation](https://huggingface.co/docs/datasets)

---

**Project status:** Qwen3-VL 8B full benchmark completed. Further model evaluation and comparison are planned.
## 9. Qwen3-VL Model Comparison

Both Qwen3-VL models were evaluated on the same RealWorldQA test split containing 765 samples, using the same Ollama-based evaluation methodology.

### Benchmark Results

| Metric | Qwen3-VL 4B | Qwen3-VL 8B |
|---|---:|---:|
| Total Samples | 765 | 765 |
| Successful Inferences | 764 | 765 |
| Failed Inferences | 1 | 0 |
| Correct Answers | 521 | 537 |
| Incorrect Answers | 243 | 228 |
| Accuracy | 68.19% | 70.20% |
| Average Inference Time | 28.47 sec | 15.88 sec |

### Key Observations

- Qwen3-VL 8B achieved 70.20% accuracy, compared with 68.19% for the 4B model.
- The 8B model achieved approximately 2.01 percentage points higher accuracy.
- The 8B model also recorded a lower average inference time in this experiment.
- The 4B benchmark had one failed inference, while all 765 samples were successfully processed by the 8B model.

### Result Files

**Qwen3-VL 4B**
- `results/qwen3vl_realworldqa_4b.csv`
- `results/qwen3vl_realworldqa_4b.jsonl`
- `reports/benchmark_report_4b.md`

**Qwen3-VL 8B**
- `results/qwen3vl_realworldqa_full.csv`
- `results/qwen3vl_realworldqa_full.jsonl`
- `reports/benchmark_report_8b.md`

### Comparison Conclusion

In this experiment, Qwen3-VL 8B outperformed Qwen3-VL 4B in both measured accuracy and average inference time. These findings are specific to the tested hardware, Ollama runtime and benchmark configuration.
