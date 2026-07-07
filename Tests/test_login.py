from playwright.sync_api import Page, expect
from Pages.login_page import LoginPage

def test_valid_login(page: Page):

    page.goto("https://www.zenclass.in/login")
    

    login = LoginPage(page)
    login.login(
        "priya.venkatraman91@gmail.com",
        "ABCD1234"
    )
    login.close_popup()
    

    expect(page).to_have_url("https://www.zenclass.in/dashboard")
        
def verify_login_page_elements(self):

        self.verify_visible(
            self.locators.username
        )

        self.verify_visible(
            self.locators.password
        )

        self.verify_visible(
            self.locators.login_button
        )
    

def test_invalid_username(page: Page):
    page.goto("https://www.zenclass.in/login")

    login = LoginPage(page)
    login.login(
        "priya.venkatraman91@gmail.co",
        "ABCD1234"
    )
    login.close_popup()
    expect(page.locator("xpath=//p[normalize-space()='*Invalid email!']")).to_be_visible()

def test_invalid_password(page: Page):
    page.goto("https://www.zenclass.in/login")

    login = LoginPage(page)
    login.login(
        "priya.venkatraman91@gmail.com",
        "ABCD123"
    )
    login.close_popup()
    expect(page.locator("xpath=//p[normalize-space()='*Incorrect password!']")).to_be_visible()

def test_blank_username(page: Page):
    page.goto("https://www.zenclass.in/login")

    login = LoginPage(page)
    login.login(
        "",
        "ABCD1234"
    )
    login.close_popup()
    expect(page.locator("xpath=//p[normalize-space()='Email required!']")).to_be_visible()
    

def test_blank_password(page: Page):
    page.goto("https://www.zenclass.in/login")

    login = LoginPage(page)
    login.login(
        "priya.venkatraman91@gmail.com",
        ""
    )
    login.close_popup()
    expect(page.locator("xpath=//p[normalize-space()='Password required!']")).to_be_visible()

def test_logout(page: Page):
    page.goto("https://www.zenclass.in/login")

    login = LoginPage(page)
    login.login(
        "priya.venkatraman91@gmail.com",
        "ABCD1234"
    )
    expect(page).to_have_url(
        "https://www.zenclass.in/dashboard"
    )
    
    
    login.logout()
    expect(page).to_have_url("https://www.zenclass.in/login")
    expect(login.locators.login_button).to_be_visible()