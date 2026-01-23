import numpy as np
from insightface.app import FaceAnalysis

face_app = FaceAnalysis(name="buffalo_l")
face_app.prepare(ctx_id=0, det_size=(640, 640))


def extract_embedding(frame):
    faces = face_app.get(frame)
    if not faces:
        return None
    return faces[0].embedding


def compare_embeddings(e1, e2, threshold=0.65):
    e1 = e1 / np.linalg.norm(e1)
    e2 = e2 / np.linalg.norm(e2)
    score = float(np.dot(e1, e2))
    print('Score',score)
    return score >= threshold, score
