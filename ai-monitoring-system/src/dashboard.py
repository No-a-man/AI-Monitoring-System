import streamlit as st
import json

st.title("🤖 AI Behavior & Performance Monitoring")

with open("logs/telemetry_log.json") as f:
    telemetry = json.load(f)

with open("logs/evaluation_log.json") as f:
    evaluations = json.load(f)

st.header("Telemetry Data")
st.json(telemetry)

st.header("Evaluation Results")
for r in evaluations:
    st.write(f"**Prompt:** {r['prompt']}")
    st.write(f"Response: {r['response']}")
    st.write(f"Ground Truth: {r['ground_truth']}")
    st.write(f"Similarity: {r['similarity']:.2f}")
    st.markdown("---")
