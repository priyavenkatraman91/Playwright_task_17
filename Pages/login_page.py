from playwright.sync_api import Page
from Locators.locators import LoginLocators
from Pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.locators = LoginLocators(page)
    
    def login(self, username: str, password: str):
        
        self.locators.username.fill(username)
        self.locators.password.fill(password)
        self.locators.login_button.click()
     
    def logout(self):
        self.close_popup()  
        self.page.wait_for_timeout(1000)

        self.locators.profile_dropdown.click()
        self.locators.logout_button.click()