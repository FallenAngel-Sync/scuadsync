from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
def index(request):
    return render(request, 'main/index.html')

def about_view(request):
    return render(request, 'main/about.html')  # Загружаем about.html

def contacts(request):
    return render(request, 'main/contacts.html')

def search(request):
    return render(request, 'main/search.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/profile/")  # Перенаправляем в профиль
        else:
            messages.error(request, "Неверный логин или пароль.")  # Показываем ошибку
    return render(request, "main/login.html")

def register_view(request):
    return render(request, 'main/register.html')

def contacts_view(request):
    contacts = [
        {"name": "Telegram", "url": "", "icon": "telegram-icon.png"},
        {"name": "Discord", "url": "", "icon": "discord-icon.png"},
        {"name": "VK", "url": "", "icon": "vk-icon.png"},
        {"name": "Email", "url": "", "icon": "mail-icon.png"},
    ]
    return render(request, 'main/contacts.html')

def home_view(request):
    return render(request, 'main/index.html')  # Отображает главную страницу

from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect("/")

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, "main/profile.html", {"user": request.user})  # Отображаем профиль

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Profile

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)  # Получаем профиль пользователя
    return render(request, "main/profile.html", {"profile": profile})

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from main.forms import ProfileForm

@login_required
def edit_profile(request):
    profile = request.user.profile

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile_view', username=request.user.username)
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'main/edit_profile.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/profile/")  # Перенаправляем в профиль после успешного входа
        else:
            messages.error(request, "Неверный логин или пароль.")  # Показываем ошибку
    return render(request, "main/login.html")

def profile_view(request, username):
    profile = Profile.objects.get(user__username=username)  # Получаем профиль по username
    return render(request, "main/profile.html", {"profile": profile})

