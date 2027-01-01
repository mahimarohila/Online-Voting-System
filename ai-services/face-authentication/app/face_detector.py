import cv2

def detect_faces(image_bytes: bytes):
    # Convert uploaded image bytes into an OpenCV image
    image_array = bytearray(image_bytes)
    import numpy as np

    image = cv2.imdecode(
        np.frombuffer(image_array, dtype=np.uint8),
        cv2.IMREAD_COLOR
    )

    if image is None:
        raise ValueError("Invalid image file")

    # Load OpenCV's pre-trained Haar Cascade model
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    # Convert image to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray_image,
        scaleFactor=1.2,
        minNeighbors=8,
        minSize=(80, 80)
    )

    if len(faces) == 0:
        raise ValueError('No faces detected. Please upload a clear face image.')
    if len(faces) > 1:
        raise ValueError('Multiple faces detected. Please upload an image containting only one person.')
    

    return {
        "faces_detected": len(faces),
        "face_locations": [
            {
                "x": int(x),
                "y": int(y),
                "width": int(w),
                "height": int(h)
            }
            for x, y, w, h in faces
        ]
    }
