import sys
import os

import streamlit as st


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from core.llm_client import call_ollama
from core.prompt_builder import build_test_case_prompt

st.title("AI Test Case Generator")

user_story = st.text_area("Enter user story")

if st.button("Generate"):
    with st.status("Generating test cases...", expanded=True) as status:
        st.write("🔍 Analyzing requirements...")
        
        prompt = build_test_case_prompt(user_story)

        st.write("🧠 Calling LLM...")

        result = call_ollama(prompt)

        st.write("📋 Formatting results...")

        status.update(
            label="✅ Test cases generated",
            state="complete"
        )

    st.write(result)