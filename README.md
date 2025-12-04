# Threat Briefing Analyzer

A tiny Streamlit + spaCy app that instantly turns any security advisory into a summary + actionable checklist.

## Run locally
```bash
pip install streamlit spacy
python -m spacy download en_core_web_sm
streamlit run threat_analyzer.py
```