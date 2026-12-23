# Account Created Successfully

import random
import string
from faker import Faker

fake = Faker("en_US")


def generate_password():
    """Generate an 8-character password containing: 1 uppercase, 1 lowercase, 1 digit, 1 special character."""

    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*")
    remaining = random.choices(string.ascii_letters + string.digits + "!@#$%^&*",k=4)
    password_list = [uppercase,lowercase,digit,special] + remaining
    random.shuffle(password_list)
    return "".join(password_list)


def generate_user_data():
    password = generate_password()
    last_name = fake.last_name()

    user_data = {
        "first_name": fake.first_name(),
        "last_name": last_name,
        "email": f"{last_name.lower()}_{fake.random_number(digits=6)}@example.com",
        "phone_number": fake.numerify(text="##########"),
        "password": password,
        "confirm_password": password}
    return user_data


if __name__ == "__main__":
    user = generate_user_data()
    print("\nGenerated User Test Data")
    print("-" * 40)
    for key, value in user.items():
        print(f"{key}: {value}")

