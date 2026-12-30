from playwright.sync_api import Page, expect

class Headers:
    # a = page.get_by_role("link", name="Amazon.in")
    def __init__(self, page):
        self.amazonLogo = page.get_by_role("link", name="Amazon.in")
        self.searchBox = page.get_by_role("searchbox", name="Search Amazon.in")
        self.accountNdListBtn = page.locator("#nav-link-accountList")
        self.goBtn = page.get_by_role("button", name="Go", exact=True)

    def validating_the_visibility_of_amazonlogo(self):
        expect(self.amazonlogo).to_be_visible()

    def validating_the_visibility_of_searchbox(self):
        expect(self.searchBox).to_be_visible()

    def validating_the_visibility_of_accountsNdList(self):
        expect(self.accountNdListBtn).to_contain_text("Account & Lists")

    def fill_serachBox(self, product):
        self.searchBox.fill(product)

    def click_On_GO(self):
        self.goBtn.click()

