import json
import random
import string
from faker import Faker

fake = Faker("en_US")


def generate_password():
    characters = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        # random.choice("@!")]
        random.choice("!@#$%^&*")]

    characters += random.choices(string.ascii_letters + string.digits + "!@",k=4)
    random.shuffle(characters)
    return "".join(characters)


def generate_user_data(**kwargs):

    password = kwargs.get("password") or generate_password()
    first_name = kwargs.get("first_name") or fake.first_name()
    last_name = kwargs.get("last_name") or fake.last_name()
    occupations = ["Doctor", "Student", "Engineer", "Scientist"]
    genders = ["Male", "Female"]

    user_data = {
        "first_name": first_name,
        "last_name": last_name,
        # "email": kwargs.get("email",f"{first_name.lower()}_{last_name.lower()}@example.com"),
        "email": kwargs.get("email", f"{last_name.lower()}_{fake.random_number(digits=6)}@example.com"),
        "phone_number": kwargs.get("phone_number",fake.numerify(text="##########")),
        "occupation": kwargs.get("occupation") or random.choice(occupations),
        "gender" : kwargs.get("gender") or random.choice(genders),
        "password": password,
        "confirm_password": kwargs.get("confirm_password") or password}
    return user_data


def save_credentials(user_data, filename="Data/user_credentials.json"):
    credentials = {"userEmail": user_data["email"],"userPassword": user_data["password"]}

    try:
        with open(filename, "r") as file:
            existing_data = json.load(file)

    except FileNotFoundError:
        existing_data = {"user_credentials": []}

    existing_data["user_credentials"].append(credentials)

    with open(filename, "w") as file:
        json.dump(existing_data, file, indent=4)

    print(f"Credentials saved for: {user_data['email']}")


def save_customerData(user_data, filename="Data/customer_data.json"):
    customerData = {"first_name": user_data["first_name"],
                    "last_name": user_data["last_name"],
                    "userEmail": user_data["email"],
                    "phone_number": user_data["phone_number"],
                    "occupation": user_data["occupation"],
                    "gender": user_data["gender"],
                    "password": user_data["password"],
                    "confirm_password": user_data["confirm_password"]}

    try:
        with open(filename, "r") as file:
            existing_data = json.load(file)

    except FileNotFoundError:
        existing_data = {"customer_details": []}

    existing_data["customer_details"].append(customerData)

    with open(filename, "w") as file:
        json.dump(existing_data, file, indent=4)

    print(f"Customer Data saved for: {user_data['email']}")


if __name__ == "__main__":
    number_of_users = 5
    for _ in range(number_of_users):
        user = generate_user_data()
        print(user)
        save_credentials(user)
        save_customerData(user)
