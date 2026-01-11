
import os
import hashlib
import getpass

MASTER_FILE = "master.key"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def setup_master_password():
    if not os.path.exists(MASTER_FILE):
        print("🔐 Set a master password (first time setup)")
        password = getpass.getpass("Create master password: ")
        confirm = getpass.getpass("Confirm master password: ")

        if password != confirm:
            print("❌ Passwords do not match. Try again.")
            exit()

        hashed = hash_password(password)
        with open(MASTER_FILE, "w") as file:
            file.write(hashed)

        print("✅ Master password set successfully!")

def verify_master_password():
    if not os.path.exists(MASTER_FILE):
        setup_master_password()

    password = getpass.getpass("Enter master password: ")
    hashed = hash_password(password)

    with open(MASTER_FILE, "r") as file:
        stored_hash = file.read()

    if hashed != stored_hash:
        print("❌ Incorrect master password!")
        exit()
