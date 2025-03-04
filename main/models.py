from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)  # Связь 1 к 1 с пользователем
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)  # Фото профиля
    bio = models.TextField(blank=True, null=True)  # Биография
    faceit_level = models.IntegerField(blank=True, null=True)  # Уровень Faceit (если API)
    role = models.CharField(max_length=50, blank=True, verbose_name="Роль в команде")
    age = models.PositiveIntegerField(blank=True, null=True, verbose_name="Возраст")
    prime_time = models.CharField(max_length=100, blank=True, verbose_name="Прайм-тайм")
    faceit_stats = models.JSONField(blank=True, null=True, verbose_name="Faceit статистика")
    discord = models.CharField(max_length=100, blank=True, verbose_name="Discord")
    vk = models.URLField(blank=True, verbose_name="VK")
    telegram = models.CharField(max_length=100, blank=True, verbose_name="Telegram")

def __str__(self):
        return self.user.username

