
from cryptography.fernet import Fernet
import os

def generate_key():
    if not os.path.exists("secret.key"):
        key =Fernet.generate_key()
        with open("secret.key","wb") as key_file:
            key_file.write(key)
    
def load_key():
    return open("secret.key","rb").read()

def get_cipher():
    key = load_key()
    return Fernet(key)

def encrypt_password(password):
    cipher = get_cipher()
    encrypted = cipher.encrypt(password.encode())
    return encrypted.decode()

def decrypt_password(encrypted_password):
    cipher = get_cipher()
    decrypted = cipher.decrypt(encrypted_password.encode())
    return decrypted.decode()


    

