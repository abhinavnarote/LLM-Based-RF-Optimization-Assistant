
# LLM-Powered RF Optimization Assistant

**Description**: An AI assistant that analyzes 4G/5G KPI datasets and generates RF optimization recommendations using an LLM.
This repository is a demo-ready, GitHub-friendly project tailored for telecom engineers transitioning into AI/ML roles.

## Features
- KPI ingestion (CSV)
- Data cleaning & feature engineering
- Aggregation & anomaly detection (IsolationForest)
- LLM-driven engineering recommendations (OpenAI example)
- Streamlit UI for quick demos

## Folder structure
```
ai-rf-optimization-assistant/
├── data/                    # sample KPI CSV data
├── src/                     # source modules (preprocess, analysis, llm wrapper, ui)
├── README.md
├── requirements.txt
```
## Quickstart (local)
1. Clone the repo.
2. Create a virtualenv and install dependencies:
```bash
python -m venv venv
source venv/bin/activate   # macOS / Linux
venv\Scripts\activate    # Windows
pip install -r requirements.txt
```
3. Run the Streamlit demo:
```bash
streamlit run src/ui_streamlit.py
```
4. To enable LLM recommendations, set your OpenAI key in the environment:
```bash
export OPENAI_API_KEY='sk-...'
# or on Windows (PowerShell): $env:OPENAI_API_KEY = 'sk-...'
```
## Notes & Security
- The project includes an example integration using OpenAI's API. **Do not commit** your API keys to source control.
- You can replace the `src/llm_engine.py` call with other providers or local LLMs as needed.

## Next steps / Extensions
- Add a Dockerfile for containerized deployment.
- Integrate LangChain for prompt orchestration.
- Add a scheduler to run daily KPI checks and post reports to Slack/Teams.
- Add unit tests and CI config (GitHub Actions).

---
Generated on: 2025-12-05T22:50:42.003855 UTC
