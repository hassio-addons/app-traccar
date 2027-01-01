"""Tests for Traccar."""

from pytest_homeassistant_app import App, OpenPage
from pytest_homeassistant_app.basics import *  # noqa: F403


async def test_works_in_a_browser(shared_app: App, open_page: OpenPage) -> None:
    """Traccar opens, but it gets a 404 when it asks who is logged in."""
    page = await open_page(shared_app.webui, check=False)
    await page.get_by_role("button", name="Register").first.wait_for()
