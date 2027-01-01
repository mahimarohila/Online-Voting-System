from app.face_enrollment import generate_face_embedding

image_path = 'test_images/voter.jpg'
try:
    embedding = generate_face_embedding(image_path)

    print('Face enrollment successful!')
    print('Embedding type:', type(embedding))
    print('Embedding shape:', embedding.shape)
    print('Embedding sample:', embedding[:5])

except ValueError as e:
    print('Error:', e)