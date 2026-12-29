from playwright.sync_api import Page, expect
import pytest

@pytest.fixture()
def application_setup(page: Page):
    page.goto("https://www.amazon.in/")