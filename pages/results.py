from playwright.sync_api import Page, expect

class Results:
    def __init__(self, page):
        self.resultsText = page.get_by_role("heading", name="Results", exact=True)
        self.freeDeliveryText =page.get_by_text("Eligible for Free Delivery")
        self.brandsText = page.get_by_text("Brands", exact=True)

    def validate_the_visiblity_of_resulutstext(self):
        expect(self.resultsText).to_be_visible()

    def validate_the_visiblity_of_freeDeliveryText(self):
            expect(self.freeDeliveryText).to_be_visible()

    
    def validate_the_visiblity_of_brandsText(self):
            expect(self.brandsText).to_be_visible()