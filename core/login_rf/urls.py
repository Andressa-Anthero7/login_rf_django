from django.urls import path
from . import views

urlpatterns = [
    path("face_login/", views.face_login, name="face_login"),
    path("register_face/", views.register_face, name="register_face"),
    path("verify/", views.verify_face, name="face_verify"),
]
