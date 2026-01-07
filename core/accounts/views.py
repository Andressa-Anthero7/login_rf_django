from django.shortcuts import render
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required

from django.http import HttpResponse

def home(request):
    return HttpResponse("Django iniciado com sucesso 🚀")

def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        if password != password2:
            messages.error(request, "As senhas não coincidem")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Usuário já existe")
            return redirect("register")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Usuário criado com sucesso")
        return redirect("login")

    return render(request, "accounts/register.html")

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("rf")
        else:
            messages.error(request, "Usuário ou senha inválidos")
            return redirect("login")

    return render(request, "accounts/login.html")

def rf(request):
    return HttpResponse("Reconhecimento Facial")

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

