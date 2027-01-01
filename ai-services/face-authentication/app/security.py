import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv

load_dotenv()

# Load encryption key from environment
ENCRYPTION_KEY = os.getenv("FACE_ENCRYPTION_KEY")

if not ENCRYPTION_KEY:
    raise ValueError('FACE_ENCRYPTION_KEY is missing from .env file')

cipher = Fernet(ENCRYPTION_KEY.encode())


def encrypt_embedding(embedding):
    # Encrypt a face embedding
    embedding_bytes = embedding.tobytes()
    encrypted_data = cipher.encrypt(embedding_bytes)

    return encrypted_data

def decrypt_embedding(encrypted_data):
    # Decrypt a face embedding
    decrypted_data = cipher.decrypt(encrypted_data)

    import numpy as np
    embedding = np.frombuffer(decrypted_data, dtype=np.float32)

    return embedding