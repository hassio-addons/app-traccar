"""Tests for Traccar."""

from pytest_homeassistant_app import App, OpenPage
from pytest_homeassistant_app.basics import *


async def test_works_in_a_browser(shared_app: App, open_page: OpenPage) -> None:
    """Traccar opens, but it gets a 404 when it asks who is logged in."""
    page = await open_page(shared_app.webui, check=False)
    await page.get_by_role("button", name="Register").first.wait_for()


async def test_ingress_works_in_a_browser(shared_app: App, open_page: OpenPage) -> None:
    """Traccar also opens below the path of Ingress, with all of its files found."""
    page = await open_page(shared_app.ingress, check=False)
    await page.get_by_role("button", name="Register").first.wait_for()


async def test_ingress_sets_the_root_of_the_page(shared_app: App) -> None:
    """The start page is told to find its files below the path of Ingress."""
    response = await shared_app.ingress.get(shared_app.ingress.start)
    assert '<base href="/"' not in response.text
