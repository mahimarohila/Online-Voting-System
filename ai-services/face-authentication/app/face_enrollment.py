from deepface import DeepFace
import numpy as np

def generate_face_embedding(image_path: str):
    # Generate a face embedding from a voter image

    try:
        result = DeepFace.represent(
            img_path=image_path,
            model_name='Facenet',
            detector_backend='opencv',
            enforce_detection=True
        )
        embedding = result[0]['embedding']

        return np.array(embedding, dtype=np.float32)

    except Exception as e:
        raise ValueError(f'Face enrollment failed: {str(e)}')