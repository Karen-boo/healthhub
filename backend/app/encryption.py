from cryptography.fernet import Fernet
import os

# In a real app, this key would be in your .env file
# Generate one using Fernet.generate_key().decode()
ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY", "b'7_X0j9Vp9W1_HnQ_L8V8Nf4WzK9eM-v6-R4X2Q8='")
cipher_suite = Fernet(ENCRYPTION_KEY.encode())

def encrypt_data(data: str) -> str:
    if not data: return None
    return cipher_suite.encrypt(data.encode()).decode()

def decrypt_data(encrypted_data: str) -> str:
    if not encrypted_data: return None
    return cipher_suite.decrypt(encrypted_data.encode()).decode()