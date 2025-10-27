import re
from playwright.sync_api import Page, expect


def test_login_and_outlet_details(page: Page) -> None:
    page.set_default_timeout(7000)
    page.goto("https://test-menumitra-stats-v2.netlify.app/login", wait_until="domcontentloaded")

    # Login
    mobile = page.get_by_role("textbox", name="Mobile Number")
    expect(mobile).to_be_visible()
    mobile.fill("99999999999")
    page.get_by_role("button", name="Send OTP").click()

    # Enter OTP 1234
    page.get_by_role("textbox").nth(0).fill("1")
    page.get_by_role("textbox").nth(1).fill("2")
    page.get_by_role("textbox").nth(2).fill("3")
    page.get_by_role("textbox").nth(3).fill("4")

    # Search and select outlet
    page.get_by_role("button", name="Select Outlet").click()
    search = page.get_by_role("textbox", name="Search by name, code,")
    expect(search).to_be_visible()
    search.fill("shubhangi hotel")
    candidate = page.get_by_text(re.compile(r"shubhangi\s+hotel.*491779", re.I))
    expect(candidate).to_be_visible()
    candidate.click()

    # Navigate to outlet details and back
    page.get_by_role("button", name="Refresh data").click()
    page.get_by_role("link", name="Go to Outlet Details").click()
    page.get_by_role("button", name="Go back").click()
