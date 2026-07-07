from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        
    def __init__(self, page: Page):
        self.page = page


    def verify_visible(self, locator):
        expect(locator).to_be_visible()


    def verify_url(self, url):
        expect(self.page).to_have_url(url)

    def click(self):
        self.page.click()

    def fill(self, text):
        self.page.fill(text)
    
    def close_popup(self):

        popup = self.page.locator("button.custom-close-button")

        try:
            if popup.is_visible():
                popup.click(force=True)
                print("Popup closed")

                # wait until popup disappears
                popup.wait_for(state="hidden")

        except TimeoutError:
            print("No popup displayed")