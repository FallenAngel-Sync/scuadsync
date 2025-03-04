from . import views
from .views import index, about_view, contacts, search
from django.urls import path
from .views import login_view, logout_view, profile_view  # Проверяем, что logout_view есть
from django.urls import path
from main.views import edit_profile
from main.views import edit_profile, profile_view


urlpatterns = [
    path('', index, name='home'),
    path('', index, name='home'),
    path('about/', views.about_view, name='about'),
    path('contacts/', contacts, name='contacts'),
    path('search/', search, name='search'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('contacts/', views.contacts_view, name='contacts'),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("profile/", profile_view, name="profile"),
    path('profile/<str:username>/', profile_view, name="profile_view"),
    path('edit-profile/', edit_profile, name='edit_profile'),





]

