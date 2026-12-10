from cryptography.fernet import Fernet
import os

key = os.getenv("TOKEN_SECRET_KEY")
fernet = Fernet(key)


def encrypt_token(token):
    return fernet.encrypt(token.encode()).decode()


def decrypt_token(token):
    return fernet.decrypt(token.encode()).decode()