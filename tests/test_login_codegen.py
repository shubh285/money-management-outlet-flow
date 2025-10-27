from playwright.sync_api import Page, expect


def test_statistics_filters(page: Page) -> None:
    page.set_default_timeout(7000)
    page.goto("https://test-menumitra-stats-v2.netlify.app/login", wait_until="domcontentloaded")

    # The page might require auth from other test to reach statistics; ensure link exists
    stats_link = page.get_by_role("link", name="Go to Statistics")
    expect(stats_link).to_be_visible()
    stats_link.click()

    page.get_by_role("button", name="Refresh data").click()
    page.get_by_role("button", name="Today").click()
    page.get_by_role("button", name="Last 30 Days").click()
    page.get_by_role("button", name="Last Month").click()
