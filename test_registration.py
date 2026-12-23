from Utils.Registration_data_generator import generate_user_data, save_customerData, save_credentials
from PageObject.RegistrationPage import RegistrationPage

registration_url = "https://rahulshettyacademy.com/client/#/auth/register"

def test_user_registration(page):
    for i in range(10):
        print(f"\nRegistering user {i + 1} of 10")
        user_data = generate_user_data()
        registration_page = RegistrationPage(page)
        page.goto(registration_url)
        registration_page.register_user(user_data)
        save_credentials(user_data)
        save_customerData(user_data)
        print(f"Successfully registered: {user_data['email']}")
