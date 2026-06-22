# AI Test Case Generator

An AI-powered tool that generates QA test cases from user stories using local LLMs (Ollama) or OpenAI API.

---

## 🚀 Features

- Generate test cases from user stories
- Positive / Negative / Edge / Security test cases
- Test data generation
- Requirement analysis
- Export to CSV / JSON (optional)

---

## 🧠 Tech Stack

- Python
- Streamlit
- Ollama (local LLM) / OpenAI API
- Pandas

---

## 📦 Setup

### 1. Install dependencies
    pip install -r requirements.txt

### 2. Start Ollama
    ollama run gemma3:4b

or

    ollama run qwen3:4b
### 3. Run app
    streamlit run app.py