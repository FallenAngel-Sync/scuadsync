from django.shortcuts import render, redirect  # Оставляем только один импорт render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib import messages  # Добавляем import для сообщений ошибок

# --- Главная страница ---
def home_view(request):
    return render(request, 'main/index.html')  # Отображаем index.html

# --- Тестовая страница ---
def test_page(request):
    return render(request, 'test.html')

# --- Вход ---
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")  # Используем .get() вместо []
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)  # Запоминаем пользователя в сессии
            return redirect("/")  # Перенаправляем на главную
        else:
            messages.error(request, "Неверный логин или пароль.")  # Добавляем сообщение об ошибке
    return render(request, "main/login.html")

# --- Выход ---
def logout_view(request):
    logout(request)
    return redirect("/")  # Перенаправляем на главную страницу после выхода

# --- Профиль (только для авторизованных пользователей) ---
@login_required
def profile_view(request):
    return HttpResponse(f"Вы вошли как {request.user.username}")
