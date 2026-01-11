
print("main.py started")

from encryption import generate_key, encrypt_password, decrypt_password
from manager import add_password, load_passwords, delete_password
from authentication import verify_master_password

def show_menu():
    print("\n--- PASSWORD MANAGER ---")
    print("1. Add password")
    print("2. View passwords")
    print("3. Delete password")
    print("4. Exit")

def main():
    # 🔐 Master password check FIRST
    verify_master_password()

    # 🔑 Ensure encryption key exists
    generate_key()

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            website = input("Enter website name: ")
            username = input("Enter username: ")
            password = input("Enter password: ")

            encrypted = encrypt_password(password)
            add_password(website, username, encrypted)

            print("✅ Password saved successfully!")

        elif choice == "2":
            data = load_passwords()
            if not data:
                print("⚠ No passwords stored.")
            else:
                for site, info in data.items():
                    decrypted = decrypt_password(info["password"])
                    print("\nWebsite:", site)
                    print("Username:", info["username"])
                    print("Password:", decrypted)

        elif choice == "3":
            website = input("Enter website to delete: ")
            if delete_password(website):
                print("✅ Password deleted.")
            else:
                print("❌ Website not found.")

        elif choice == "4":
            print("Exiting password manager. Bye 👋")
            break

        else:
            print("❌ Invalid choice. Try again.")

# 🔴 THIS LINE IS CRITICAL
if __name__ == "__main__":
    main()
