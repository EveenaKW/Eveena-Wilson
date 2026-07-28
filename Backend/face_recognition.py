from insightface.app import FaceAnalysis

face_app = None

def load_model():
    global face_app

    if face_app is None:
        face_app = FaceAnalysis(
            name="buffalo_l",
            providers=["CPUExecutionProvider"]
        )

        face_app.prepare(
            ctx_id=0,
            det_size=(640, 640)
        )

    return face_app


def get_face_embedding(frame):
    app = load_model()

    faces = app.get(frame)

    if len(faces) == 0:
        return None

    return faces[0].embedding