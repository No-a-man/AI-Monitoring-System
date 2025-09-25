import time
import random

class MockLLM:
    def __init__(self):
        self.responses = {
            "What is AI?": "AI is the simulation of human intelligence in machines.",
            "Define ML": "Machine Learning is a subset of AI focused on learning from data.",
            "Capital of France?": "The capital of France is Paris."
        }

    def generate(self, prompt: str) -> str:
        start = time.time()
        time.sleep(random.uniform(0.2, 0.6))  # Simulate latency
        response = self.responses.get(prompt, "I don’t know.")
        latency = time.time() - start
        return response, latency
