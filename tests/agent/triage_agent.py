import os
import json
from google import genai

def triage_failure(test_name: str, error_trace: str, dom_snippet: str = "") -> dict:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "category": "Demo Mode (No API Key)",
            "root_cause": "Set GEMINI_API_KEY to enable live LLM triage.",
            "suggested_fix": "Verify locator against current accessibility tree."
        }

    client = genai.Client(api_key=api_key)
    prompt = f"""
You are a Senior Quality Engineering AI Triage Agent.
Analyze the following Playwright test failure and return a JSON object with keys:
- "category": one of ["App Bug", "Flaky/Broken Selector", "Environment/Timeout", "Test Data Issue"]
- "root_cause": concise 1-2 sentence explanation
- "suggested_fix": actionable fix or locator update

Test Name: {test_name}
Error Trace:
{error_trace}

DOM Snippet (if available):
{dom_snippet[:1500]}
"""
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    return json.loads(response.text)

if __name__ == "__main__":
    sample = triage_failure(
        test_name="test_intentional_broken_selector",
        error_trace="TimeoutError: Locator.click: Timeout 3000ms exceeded. Waiting for get_by_role('button', name='Download Nonexistent PDF')",
        dom_snippet="<section><button>Read QA Engineering Notes</button><a href='...'>LinkedIn Profile</a></section>"
    )
    print(json.dumps(sample, indent=2))
