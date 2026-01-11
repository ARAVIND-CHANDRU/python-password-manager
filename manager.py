
import json
import os

FILE_NAME = "passwords.json"

def load_passwords():
    if not os.path.exists(FILE_NAME):
        return {}
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_passwords(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_password(website, username, encrypted_password):
    data = load_passwords()
    data[website] = {
        "username": username,
        "password": encrypted_password
    }
    save_passwords(data)

def delete_password(website):
    data = load_passwords()
    if website in data:
        del data[website]
        save_passwords(data)
        return True
    return False
