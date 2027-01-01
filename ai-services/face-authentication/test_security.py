from app.face_enrollment import generate_face_embedding
from app.security import encrypt_embedding, decrypt_embedding
import numpy as np

image_path = 'test_images/voter.jpg'

# Generate embedding
original_embedding = generate_face_embedding(image_path)

# Encrypt embedding
encrypted_embedding = encrypt_embedding(original_embedding)

# Decrypt embedding
decrypted_embedding = decrypt_embedding(encrypted_embedding)

print('Original shape:', original_embedding.shape)
print('Encrypted type:', type(encrypted_embedding))
print('Encrypted length:', len(encrypted_embedding))
print('Decrypted shape:', decrypted_embedding.shape)
print(
    'Embedding match:', np.allclose(original_embedding, decrypted_embedding)
)