# Gemma 4 12B – RealWorldQA Benchmark Report

## 1. Experiment Overview

This experiment evaluates the visual question-answering performance of the Gemma 4 12B vision-language model using the RealWorldQA test dataset.

The evaluation was conducted locally using Ollama. The same RealWorldQA questions and image mapping used in the earlier Qwen3-VL experiments were used for this evaluation.

The objective was to measure the model's answer accuracy, inference performance and ability to process real-world visual question-answering tasks.

**Evaluation note:** This is a local Ollama-based evaluation, not an official reproduction of the benchmark or the evaluation methodology reported in the Gemma research paper.

## 2. Model Configuration

| Parameter | Configuration |
|---|---|
| Model | Gemma 4 12B |
| Ollama model tag | `gemma4:12b` |
| Architecture | Gemma 4 |
| Parameters | Approximately 11.9B |
| Quantization | Q4_K_M |
| Runtime | Ollama |
| API | Ollama Chat API |
| Dataset | `xai-org/RealworldQA` |
| Split | `test` |
| Total samples | 765 |
| Thinking mode | Disabled |
| Temperature | 0 |

## 3. Hardware and Software Environment

The experiment was performed on the following local system:

| Component | Configuration |
|---|---|
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU |
| GPU VRAM | Approximately 6 GB |
| CPU | Intel Core i5-12450HX |
| System RAM | Approximately 16 GB |
| Operating System | Windows |
| Python | 3.10.11 |
| Inference Runtime | Ollama |

The model was successfully loaded and tested locally with image inputs.

## 4. Benchmark Results

| Metric | Result |
|---|---:|
| Total dataset samples | 765 |
| Successful inferences | 765 |
| Failed inferences | 0 |
| Correct answers | 490 |
| Incorrect answers | 275 |
| Accuracy | **64.05%** |
| Average inference time | **6.60 seconds** |

Accuracy:

`(490 / 765) × 100 = 64.05%`

All 765 samples were processed successfully, with no failed inference records.

## 5. Evaluation Methodology

The evaluation used the existing RealWorldQA question and image mapping from the local benchmark workspace.

The evaluation process involved:

1. Loading the existing RealWorldQA test samples and corresponding images.
2. Sending each image and its associated question to the Gemma 4 12B model through the Ollama API.
3. Running inference with thinking disabled and temperature set to zero.
4. Recording the model's generated answer and inference time.
5. Comparing the generated answer with the expected answer using the benchmark's rule-based scoring implementation.
6. Saving the individual sample results in CSV and JSONL formats.

### Answer Scoring

The evaluation uses answer-prefix matching for applicable answer types and normalized exact matching for other answers.

- Multiple-choice answers: evaluated using the answer prefix.
- Yes/No answers: evaluated using the initial answer word.
- Other answers: evaluated using normalized text matching.

This scoring approach does not perform semantic evaluation. Answers with equivalent meanings but different wording may be marked incorrect.

## 6. Result Files

The following files contain the Gemma 4 12B benchmark outputs:

- `results/gemma4_12b_realworldqa.csv`
- `results/gemma4_12b_realworldqa.jsonl`
- `reports/benchmark_report_gemma4_12b.md`
- `scripts/benchmark_gemma4_ollama.py`

The CSV file contains the structured sample-level results, while the JSONL file preserves the recorded inference outputs.

## 7. Observations

- Gemma 4 12B successfully processed all 765 RealWorldQA test samples.
- The model achieved 490 correct answers, resulting in an accuracy of 64.05%.
- No inference failures were recorded.
- The measured average inference time was 6.60 seconds per sample.
- The model successfully handled image-based questions through the local Ollama runtime.

These observations apply to the tested model configuration, hardware and evaluation implementation.

## 8. Limitations

- This is a local Ollama-based evaluation, not an official benchmark reproduction.
- The model was evaluated using a quantized Q4_K_M configuration.
- Rule-based scoring may not recognize semantically equivalent answers.
- Inference performance depends on hardware resources, runtime conditions and model configuration.
- Results should not be directly equated with officially published Gemma benchmark scores.
- Differences in evaluation implementation and prompting should be considered when comparing results across model families.

## 9. Conclusion

Gemma 4 12B completed all 765 samples of the RealWorldQA test split, achieving 64.05% accuracy with an average inference time of 6.60 seconds.

The experiment establishes a local evaluation baseline for Gemma 4 12B alongside the previously completed Qwen3-VL 4B and 8B experiments.

Further analysis can focus on model-wise accuracy differences, inference performance and the limitations of rule-based answer scoring.