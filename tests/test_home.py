import re
from playwright.sync_api import Page, expect
import pytest

from pages.headers import Headers

@pytest.mark.e2e
def test_validatingUIOfHomeScreens(page: Page, application_setup):
    headersObj = Headers(page)
    headersObj.validating_the_visibility_of_amazonlogo()
    headersObj.validating_the_visibility_of_searchbox()
    headersObj.validating_the_visibility_of_accountsNdList()
