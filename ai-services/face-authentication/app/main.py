from fastapi import FastAPI, UploadFile, File, HTTPException
from app.face_detector import detect_faces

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