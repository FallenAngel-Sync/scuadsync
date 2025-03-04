from django import forms
from main.models import Profile

class ProfileForm(forms.ModelForm):
    avatar = forms.ImageField(
        label="Загрузите новый аватар",  # Изменяем подпись для загрузки
        widget=forms.ClearableFileInput(attrs={'class': 'custom-file-input'})
    )

    class Meta:
        model = Profile
        fields = ['avatar', 'bio', 'faceit_level', 'role', 'age', 'prime_time', 'discord', 'vk', 'telegram']
        labels = {
            'bio': 'О себе',
            'faceit_level': 'Уровень Faceit',
            'role': 'Роль в команде',
            'age': 'Возраст',
            'prime_time': 'Прайм-тайм',
            'discord': 'Discord',
            'vk': 'VK',
            'telegram': 'Telegram',
        }
