# RoadWatch V2 - Road Anomaly Intelligence

RoadWatch V2 is a local dashboard for road-scene analysis using Vision Language Models and YOLO.

## Features
- Overview and Ollama model discovery
- Road image inspection using vision models
- Sequential comparison of multiple VLMs
- Video frame extraction and analysis
- YOLO object detection
- Analytics, persistent history and CSV export

## Requirements
- Python 3.10 or later
- Ollama running locally
- At least one compatible vision model installed in Ollama

## Installation
Install dependencies:
pip install -r requirements.txt

No additional Ollama model download is required if compatible models are already installed.

## Run
python app_v2.py

Open http://127.0.0.1:7860 in your browser.

## Notes
- Ollama endpoint: http://localhost:11434
- Analysis history is stored locally in SQLite.
- Video analysis uses extracted frames selected by the user.
- YOLO detection requires its model weights and dependencies.
- The dashboard runs locally without public sharing.

RoadWatch V2
