from django.conf import settings
from django.db import models
import pickle
import base64


class FaceProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    embedding = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def set_embedding(self, vector):
        raw = pickle.dumps(vector)
        self.embedding = base64.b64encode(raw).decode("utf-8")

    def get_embedding(self):
        raw = base64.b64decode(self.embedding.encode("utf-8"))
        return pickle.loads(raw)
    
    def __str__(self):
        return self.user.username
