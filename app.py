import os
import sys

import streamlit as st

sys.path += ["task-1-maintenance-agent", "task-5-tool-calling"]
for key in ("LLM_API_KEY", "LLM_BASE_URL", "LLM_MODEL"):
    if key in st.secrets:
        os.environ[key] = st.secrets[key]

from classifier import classify
from database import save
from llm_handler import create_client, run

st.title("OpsFlo AI Assignment")
task1, task5 = st.tabs(["Task 1: Maintenance Agent", "Task 5: Tool Calling"])

with task1:
    complaint = st.text_input("Complaint", "Motor wiring is damaged")
    if st.button("Classify"):
        try:
            result = classify(complaint)
            st.json({"id": save(result), **result.model_dump()})
        except ValueError:
            st.error("Enter at least 3 characters.")

with task5:
    query = st.text_input("Request", "Calculate downtime cost for 5 hours at 2000 per hour")
    if st.button("Run"):
        try:
            st.json(run(query, create_client()))
        except Exception as error:
            st.error(f"Request failed: {type(error).__name__}")
