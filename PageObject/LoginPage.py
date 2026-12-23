from PageObject.DashBoardPage import DashBoardPage
from playwright.sync_api import expect
class LoginPage:

    def __init__(self,page):
        self.page = page
        self.email_txt = page.get_by_placeholder("email@example.com")
        self.password_txt = page.get_by_placeholder("enter your passsword")
        self.login_btn = page.get_by_role("button", name="login")
        self.sign_out_btn = page.get_by_role("button", name = "Sign Out")


        self.email_required_msg = page.get_by_text("Email is required")
        self.password_required_msg = page.get_by_text("Password is required")
        self.incorrect_credentials_msg = page.get_by_text("Incorrect email or password")



    def login(self,userName,userPassword):
        self.email_txt.fill(userName)
        self.password_txt.fill(userPassword)
        self.login_btn.click()
        dashBoardPage = DashBoardPage(self.page)
        return dashBoardPage

    def verify_email_required_validation(self):
        expect(self.email_required_msg).to_be_visible()

    def verify_password_required_validation(self):
        expect(self.password_required_msg).to_be_visible()

    def verify_Incorrect_email_password(self):
        expect(self.incorrect_credentials_msg).to_be_visible()

    def signOut(self):
        self.sign_out_btn.click()


