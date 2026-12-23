import pytest
from PageObject.RegistrationPage import RegistrationPage
from Utils.Registration_data_generator import generate_user_data


def test_two_users_two_contexts(browser):

    # Create two independent browser contexts
    user_a_context = browser.new_context()
    user_b_context = browser.new_context()

    try:
        user_a_page = user_a_context.new_page()
        user_b_page = user_b_context.new_page()

        # Generate separate user credentials
        user_a = generate_user_data()
        user_b = generate_user_data()

        # Register User A
        user_a_page.goto("https://rahulshettyacademy.com/client/#/auth/register")

        user_a_login = RegistrationPage(user_a_page).register_user(user_a)

        # Register User B
        user_b_page.goto("https://rahulshettyacademy.com/client/#/auth/register")

        user_b_login = RegistrationPage(user_b_page).register_user(user_b)

        # Verify both sessions are independent
        assert user_a_context.pages[0] is user_a_page
        assert user_b_context.pages[0] is user_b_page

        assert user_a_context.pages[0].context != user_b_context.pages[0].context

    finally:
        user_a_context.close()
        user_b_context.close()
