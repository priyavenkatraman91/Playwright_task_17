from playwright.sync_api import Page
class LoginLocators:

    def __init__(self, page: Page):

        self.page = page   
        

        self.username = page.locator(
            "xpath=//input[@placeholder='Enter your mail']"
        )

        self.password = page.locator(
            "input[type='password']"
        )

        self.login_button = page.locator(
            "xpath=//button[normalize-space()='Sign in']"
        )

        self.dashboard = page.locator(
            "xpath=//h1[normalize-space()='Dashboard']"
        )

        self.profile_dropdown = page.locator(
            "xpath=//div[@class='profile-click-icon-div']"
        )

        self.logout_button = page.locator(
            "xpath=//div[normalize-space()='Log out']"
        )

        self.close_popup_button = page.get_by_role(
        "button",
        name="Close popup"  
        )

       