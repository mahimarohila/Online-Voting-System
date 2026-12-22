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
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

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
