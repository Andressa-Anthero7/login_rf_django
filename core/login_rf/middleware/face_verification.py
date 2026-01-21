from django.shortcuts import redirect
from django.urls import reverse

class FaceVerificationMiddleware:
    """
    Middleware de 2FA biométrico por reconhecimento facial
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # Sempre obtenha a resposta padrão
        response = self.get_response(request)

        # =========================
        # EXCLUSÕES ABSOLUTAS
        # =========================
        if request.path.startswith("/admin/"):
            return response

        if request.path.startswith("/static/"):
            return response

        if request.path.startswith("/media/"):
            return response

        # =========================
        # NÃO autenticado → ignora
        # =========================
        if not request.user.is_authenticated:
            return response

        # =========================
        # Já passou no facial
        # =========================
        if request.session.get("face_verified", False):
            return response

        allowed_paths = [
            reverse("face_login"),
            reverse("register_face"),
            reverse("face_verify"),
            #reverse("logout"),
        ]

        if request.path in allowed_paths:
            return response

        return redirect("face_login")
