%%writefile ~/threat-briefing-analyzer/README.md
# Threat Briefing Analyzer

**Turn any dense security advisory, CVE, or threat intel report into an instant summary + actionable checklist — in seconds.**

Built in ~30 minutes with **Streamlit + spaCy** as a rapid POC that actually works.

Live demo → https://diebycode-threat-briefing-analyzer.streamlit.app

## Why This Exists

Every week we drown in threat briefings:

> "Guest users in Microsoft Teams can remove organization members if the setting Who can manage members is not restricted..."

→ You read → highlight → copy-paste → write a ticket → forget half the details.

This tiny app ends that. Paste any advisory → get:

- Detected products & platforms
- Risk keywords & recommended actions
- One-click actionable checklist
- JSON report for your ticketing system

Perfect for SOC analysts, threat hunters, SecOps, or anyone who reads 20+ advisories a day.

## Live Demo

https://diebycode-threat-briefing-analyzer.streamlit.app

(Deployed for free on Streamlit Community Cloud in 10 seconds)

## Screenshot

![Threat Briefing Analyzer in action](https://raw.githubusercontent.com/DieByCode/threat-briefing-analyzer/main/screenshot.png)
*(Add your own screenshot later — just drag & drop into the repo)*

## How to Run Locally

```bash
# 1. Clone the repo
git clone https://github.com/DieByCode/threat-briefing-analyzer.git
cd threat-briefing-analyzer

# 2. Install dependencies
pip install streamlit spacy

# 3. Download the English model
python -m spacy download en_core_web_sm

# 4. Launch the app
streamlit run threat_analyzer.py
