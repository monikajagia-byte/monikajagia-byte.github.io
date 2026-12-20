# AI-Powered Playwright Failure Triage Agent

A lightweight proof-of-concept demonstrating **AI-Native Quality Engineering**: combining **Playwright** E2E automation with an **LLM triage agent** to automatically classify test failures and generate actionable Root Cause Analysis (RCA).

## Architecture
1. **Execution:** PyTest + Playwright runs smoke tests against a live portfolio site.
2. **Failure Capture:** Error trace and DOM context are extracted on failure.
3. **AI Triage Agent:** `agent/triage_agent.py` classifies the defect using structured taxonomy (*App Bug*, *Flaky/Broken Selector*, *Environment/Timeout*, *Test Data Issue*) and recommends a fix.

## Quickstart
```bash
pip install -r requirements.txt
playwright install chromium
pytest tests/
python agent/triage_agent.py
