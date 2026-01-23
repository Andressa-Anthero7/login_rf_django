from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

from .models import FaceProfile
from .services.face_engine import extract_embedding, compare_embeddings
from .utils.image import decode_base64_image

from django.shortcuts import render

#@login_required
def face_login(request):
    return render(request, "login/face_login.html")

@csrf_exempt
#@login_required
@require_http_methods(["GET", "POST"])
def register_face(request):

    # 🔹 GET → mostra a câmera
    if request.method == "GET":
        return render(request, "login/face_register.html")

    # 🔹 POST → recebe a imagem
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"success": False, "error": "JSON inválido"}, status=400)

    image = payload.get("image")
    if not image:
        return JsonResponse({"success": False, "error": "Imagem ausente"}, status=400)

    frame = decode_base64_image(image)
    if frame is None:
        return JsonResponse({"success": False, "error": "Imagem inválida"}, status=400)

    embedding = extract_embedding(frame)
    if embedding is None:
        return JsonResponse({"success": False, "error": "Rosto não detectado"}, status=400)

    profile, _ = FaceProfile.objects.get_or_create(user=request.user)
    profile.set_embedding(embedding)
    profile.save()

    return JsonResponse({"success": True})

@login_required
@require_http_methods(["POST"])
def face_verify(request):
    try:
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"valid": False, "error": "JSON inválido"})

        image = payload.get("image")
        if not image:
            return JsonResponse({"valid": False, "error": "Imagem ausente"})

        frame = decode_base64_image(image)
        if frame is None:
            return JsonResponse({"valid": False, "error": "Imagem inválida"})

        # Proteção crítica
        try:
            embedding = extract_embedding(frame)
        except Exception:
            return JsonResponse({"valid": False, "error": "Erro ao processar rosto"})

        if embedding is None:
            return JsonResponse({"valid": False, "error": "Rosto não detectado"})

        profile = FaceProfile.objects.filter(user=request.user).first()
        if not profile:
            return JsonResponse({"valid": False, "error": "Face não cadastrada"})

        stored_embedding = profile.get_embedding()
        valid, score = compare_embeddings(embedding, stored_embedding)
        print(score)
        print(valid)

        if valid:
            request.session["face_verified"] = True

        return JsonResponse({
            "valid": valid,
            "score": round(float(score), 3)
        })

    except Exception:
        return JsonResponse({
            "valid": False,
            "error": "Erro interno"
        }, status=500)
