import yaml
import json
import random


def config_file_yml(file_path="./config/config.yaml"):
    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)
        return data


def load_json_file(file_path = "./testdata/user_signup_data.json"):
    with open(file_path, 'r') as file:
        data = json.load(file)
        return data[0:3]


def get_user_data_by_username(first_name, last_name, file_path = "./testdata/user_signup_data.json"):
    with open(file_path, 'r') as file:
        data = json.load(file)
        for user in data:
            if user["first_name"] == first_name and user["last_name"] == last_name:
                return user
        return None


def load_debit_card_file(file_path="./testdata/debit_cards.json"):
    with open(file_path, 'r') as file:
        data = json.load(file)
        return random.choice(data)


def load_api_user_data(file_path="./testdata/api_users_data.json"):
    with open(file_path, 'r') as file:
        data = json.load(file)
        return random.choice(data)
