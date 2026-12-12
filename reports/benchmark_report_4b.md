# Qwen3-VL 4B — RealWorldQA Benchmark Report

## 1. Experiment Overview

This experiment evaluates the Qwen3-VL 4B vision-language model on the RealWorldQA test dataset using Ollama.

The objective is to measure visual question-answering accuracy and inference performance across the benchmark dataset.

## 2. Model Configuration

| Parameter | Configuration |
|---|---|
| Model | qwen3-vl:4b |
| Runtime | Ollama |
| API | Ollama Chat API |
| Dataset | xai-org/RealworldQA |
| Split | test |
| Total samples | 765 |
| Temperature | 0 |

## 3. Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 764 |
| Failed inferences | 1 |
| Correct answers | 521 |
| Incorrect answers | 243 |
| Accuracy | 68.19% |
| Average inference time | 28.47 seconds |

Accuracy is calculated using successful inferences only (521 / 764).

## 4. Evaluation Methodology

- Dataset: RealWorldQA test split.
- Images were processed through the Ollama API.
- Model temperature was set to 0.
- Each sample was checkpointed to JSONL and exported to CSV.
- Previously completed successful samples were skipped when resuming the benchmark.
- Multiple-choice answers were evaluated using the initial answer letter.
- Yes/No answers were evaluated using the initial answer word.
- Other answers were evaluated using normalized exact matching.

## 5. Result Files

- `results/qwen3vl_realworldqa_4b.csv`
- `results/qwen3vl_realworldqa_4b.jsonl`

## 6. Observations

The Qwen3-VL 4B model successfully processed 764 out of 765 samples, achieving 68.19% accuracy.

The benchmark recorded an average inference time of 28.47 seconds per successful sample.

One sample failed during inference and is excluded from the accuracy calculation.

## 7. Limitations

- The benchmark uses an Ollama-based evaluation implementation.
- Exact-match scoring may not recognize semantically correct answers expressed differently.
- Inference time can vary depending on system resource availability and runtime conditions.
- Results represent this specific hardware and software configuration.

## 8. Conclusion

The Qwen3-VL 4B model achieved 68.19% accuracy on the RealWorldQA test dataset, with an average inference time of 28.47 seconds.

These results provide a baseline for comparison with other Qwen3-VL model sizes.
