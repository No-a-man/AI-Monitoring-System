import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("logs/telemetry_log.json")

def log_interaction(prompt, response, latency, user_feedback=None):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "prompt": prompt,
        "response": response,
        "latency": latency,
        "feedback": user_feedback
    }

    LOG_FILE.parent.mkdir(exist_ok=True)
    if LOG_FILE.exists():
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []

    data.append(record)
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=2)
