# AI Monitoring System

A simple project to monitor AI behavior and performance by collecting telemetry data and evaluating LLM outputs.

## Features
- Telemetry collection (logs prompts, responses, latency, feedback)
- LLM evaluation (string similarity with ground truth)
- Dashboard with Streamlit

## Run
```bash
pip install -r requirements.txt
python app.py
streamlit run src/dashboard.py
```
