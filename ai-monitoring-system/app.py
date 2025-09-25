import json
from src.model import MockLLM
from src.telemetry import log_interaction
from src.evaluator import evaluate

# Load prompts and ground truth
with open("data/sample_prompts.json") as f:
    prompts = json.load(f)

with open("data/ground_truth.json") as f:
    ground_truth = json.load(f)

llm = MockLLM()
responses = []

for p in prompts:
    resp, latency = llm.generate(p)
    log_interaction(p, resp, latency, user_feedback="👍")
    responses.append({"prompt": p, "response": resp})

# Evaluate responses
results = evaluate(responses, ground_truth)

print("Evaluation complete! Check logs/evaluation_log.json")
