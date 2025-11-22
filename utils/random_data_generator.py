import random
import string
import json
from faker import Faker


def generate_random_user_data():
    titles = ['Mr', 'Mrs']
    first_names = ['John', 'Alice', 'Michael', 'Emma', 'Robert', 'Sophia']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia']
    companies = ['Google', 'Microsoft', 'Amazon', 'Tesla', 'Apple', 'Netflix']
    streets = ['Main St', 'Highland Ave', 'Oak Dr', 'Maple Ln', 'Sunset Blvd', 'Elm St']
    street_areas = ['Downtown', 'Uptown', 'Midtown', 'Old Town', 'Business District', 'West Side']
    cities = ['Springfield', 'Rivertown', 'Lakeside', 'Hillview', 'Greenfield']
    states = ['California', 'Texas', 'Florida', 'New York', 'Illinois']
    countries = ['United States', 'Canada', 'Australia', 'India', 'Israel', 'New Zealand', 'Singapore']

    street_number = random.randint(100, 9999)
    po_box = f"P.O. Box {random.randint(100, 999)}"
    zipcode = str(random.randint(10000, 99999))
    mobile_number = f"{random.randint(6000000000, 9999999999)}"

    # Random DOB
    year = random.randint(1970, 2003)
    month = random.randint(1, 12)
    day = random.randint(1, 28)  # Safe day for all months

    # Random password
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=10))

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)
    # Assemble data
    user_data = {
        "first_name": first_name,
        "last_name": last_name,
        "email": f"{first_name}{last_name}@gmail.com",
        "gender": random.choice(titles),
        "password": password,
        "date_of_birth": f"{str(day)}/{str(month)}/{str(year)}",
        "company": random.choice(companies),
        "street": f"{street_number} {random.choice(streets)}",
        "po_box": po_box,
        "street_area": random.choice(street_areas),
        "city": random.choice(cities),
        "state": random.choice(states),
        "zipcode": zipcode,
        "country": random.choice(countries),
        "mobile_number": mobile_number
    }

    return user_data


def create_signup_data():
    data = []
    for i in range(20):
        data.append(generate_random_user_data())
    return data


def create_signup_json_data():
    data = create_signup_data()
    with open("./testdata/user_signup_data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def create_login_data():
    data = []
    keys = ["first_name", "last_name", "email", "password"]
    with open("./testdata/user_signup_data.json", "r") as file:
        temp = json.load(file)

    for each in temp:
        each_temp = {k: each[k] for k in keys}
        data.append(each_temp)

    with open("./testdata/api_users_data.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


fake = Faker()


def generate_debit_card():
    return {
        "name_on_card": fake.name(),
        "card_number": fake.credit_card_number(card_type="visa"),
        "expiry_date": fake.credit_card_expire(),
        "cvc": fake.credit_card_security_code()
    }


cards = [generate_debit_card() for _ in range(3)]

with open("./testdata/debit_cards.json", "w", encoding="utf-8") as file:
    json.dump(cards, file, indent=4, ensure_ascii=False)
