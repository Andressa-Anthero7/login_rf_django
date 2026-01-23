from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required

from login_rf.models import FaceProfile

from django.http import HttpResponse

def home(request):
    return HttpResponse("Django iniciado com sucesso 🚀")

def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "As senhas não coincidem")
            return redirect("register_user")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Usuário já existe")
            return redirect("login_user")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Usuário criado com sucesso")
        return redirect("login_user") 

    return render(request, "accounts/register.html")

def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔐 Verifica se já tem face cadastrada
            if FaceProfile.objects.filter(user=user).exists():
                print('Caindo aqui kkkk')
                return render(request, "login/face_login.html")
            else:
                return redirect("register_face")

        else:
            messages.error(request, "Usuário ou senha inválidos")
            return redirect("login")

    return render(request, "accounts/login.html")

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
            user.password = make_password(new_password)
            user.save()
            messages.success(request, "Senha alterada com sucesso")
            return redirect("login")
        except User.DoesNotExist:
            messages.error(request, "Email não encontrado")
            return redirect("forgot_password")

    return render(request, "forgot_password.html")

@login_required
def dashboard(request):
    return render(request, "accounts/dashboard.html")

def logout_user(request):
    logout(request)

    # segurança extra: limpa qualquer resíduo de 2FA facial
    request.session.flush()

    return redirect("login_user")

