import pytest
from playwright.sync_api import Page, expect

PORTFOLIO_URL = "https://monikajagia-byte.github.io/"

def test_portfolio_loads_headline(page: Page):
    page.goto(PORTFOLIO_URL)
    expect(page.get_by_role("heading", name="Scaling High-Reliability Platforms")).to_be_visible()

def test_blog_filter_ai_native_qe(page: Page):
    page.goto(PORTFOLIO_URL)
    page.get_by_role("button", name="AI-Native QE").click()
    expect(page.get_by_text("Practical AI-Native QE: MCP Servers, Mocking & Failure Triage")).to_be_visible()

def test_intentional_broken_selector(page: Page):
    """Intentional failure to demonstrate AI agent triage."""
    page.goto(PORTFOLIO_URL)
    page.get_by_role("button", name="Download Nonexistent PDF").click(timeout=3000)
