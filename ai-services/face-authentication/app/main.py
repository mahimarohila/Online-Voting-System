from fastapi import FastAPI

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