import cv2

def capture_image():
    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        return None

    ret, frame = camera.read()

    camera.release()

    if not ret:
        return None

    return frame