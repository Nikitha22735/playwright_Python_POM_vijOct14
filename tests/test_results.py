import re
from playwright.sync_api import Page, expect
import pytest
from pages.headers import Headers
from pages.results import Results
from utils.dataHandling import jsonHandling

@pytest.mark.e2e
def test_validatingUIOfResultsScreens(page: Page, application_setup):    
    headersObj = Headers(page)
    resultsObj = Results(page)
    headersObj.fill_serachBox("iphone")
    creds = jsonHandling("data\\creds.json")
    headersObj.click_On_GO()
    resultsObj.validate_the_visiblity_of_resulutstext()
    resultsObj.validate_the_visiblity_of_brandsText()
    resultsObj.validate_the_visiblity_of_freeDeliveryText()
