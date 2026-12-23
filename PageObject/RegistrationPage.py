from playwright.sync_api import expect
from PageObject.LoginPage import LoginPage


class RegistrationPage:

    def __init__(self,page):
        self.page = page
        self.first_name_txt = page.get_by_placeholder("First Name")
        self.last_name_txt = page.get_by_placeholder("Last Name")
        self.email_txt = page.get_by_placeholder("email@example.com")
        self.phone_number_txt = page.get_by_placeholder("enter your number")
        self.occupation_dropdown = page.get_by_role("combobox")
        # self.gender_radio = page.locator('input[formcontrolname="gender"]')
        self.password_txt = page.locator("#userPassword")
        self.confirm_password_txt = page.locator("#confirmPassword")
        self.checkbox = page.get_by_role("checkbox")
        self.register_btn = page.get_by_role("button", name="Register")
        self.account_created_msg = page.get_by_text("Account Created Successfully")
        self.login_button = page.get_by_role("button", name="Login")
        self.register_here_link = page.get_by_text("Register here", exact=True)
        # self.register_here_link = page.get_by_role("link", name="Register here")


    def register_user(self,user_data):
        self.first_name_txt.fill(user_data["first_name"])
        self.last_name_txt.fill(user_data["last_name"])
        self.email_txt.fill(user_data["email"])
        self.phone_number_txt.fill(user_data["phone_number"])
        self.occupation_dropdown.select_option(user_data["occupation"])
        self.page.locator(f'input[formcontrolname="gender"][value="{user_data["gender"]}"]').check()
        self.password_txt.fill(user_data["password"])
        self.confirm_password_txt.fill(user_data["confirm_password"])
        self.checkbox.check()
        self.register_btn.click()
        expect(self.account_created_msg).to_be_visible()
        self.login_button.click()
        loginPage = LoginPage(self.page)
        return loginPage
        # self.register_here_link.click()