import json
from pathlib import Path
from difflib import SequenceMatcher

LOG_FILE = Path("logs/evaluation_log.json")

def string_similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def evaluate(responses, ground_truths):
    results = []
    for r in responses:
        gt = ground_truths.get(r["prompt"], "")
        score = string_similarity(r["response"], gt)
        results.append({
            "prompt": r["prompt"],
            "response": r["response"],
            "ground_truth": gt,
            "similarity": score
        })

    with open(LOG_FILE, "w") as f:
        json.dump(results, f, indent=2)

    return results
