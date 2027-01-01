from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from app.face_detector import detect_faces
from app.face_enrollment import generate_face_embedding
from app.security import encrypt_embedding
import numpy as np
import cv2

app = FastAPI(
    title="Online Voting System - Face Authentication",
    description="Face authentication service for voter identity verification",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Face Authentication Service is running",
        "status": "success"
    }

@app.get("/health")
def health_check():
    return {
        "service": "face-authentication",
        "status": "healthy"
    }

@app.post('/detect-face')
async def detect_face_endpoint(file: UploadFile = File(...)):
    try:
        image_bytes = await file.read()
        result = detect_faces(image_bytes)

        return {
            "status": "success",
            "filename": file.filename,
            **result
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/enroll-face')
async def enroll_face_endpoint(
    file: UploadFile = File(...),
    content: bool = Form(...)
):
    if not content:
        raise HTTPException(status_code=400, detail="Voter content is required for face enrollment")

    try:
        image_bytes = await file.read()

        if not image_bytes:
            raise ValueError("Empty image uploaded")

        # Validate that exactly one face is detected
        detect_faces(image_bytes)

        # Convert image bytes to a NumPy array
        image_array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        if image is None:
            raise ValueError("Invalid image file")

        # Generate embedding directly from image data
        embedding_result = generate_face_embedding(image)

        # Encrypt embedding
        encrypted_embedding = encrypt_embedding(embedding_result)

        return {
            "status": "success",
            "message": "Face enrollment processed successfully",
            "consent": content,
            "encrypted_embedding_length": len(encrypted_embedding)
        }
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        await file.close()