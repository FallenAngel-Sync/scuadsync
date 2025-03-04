from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from main.views import home_view, login_view, logout_view, profile_view  # Проверяем, что logout_view импортирован

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),  # Главная страница
    path('login/', login_view, name="login"),  # Вход
    path('logout/', logout_view, name="logout"),  # Выход
    path('profile/', profile_view, name="profile"),  # Профиль
    path('', include('main.urls')),  # Подключаем маршруты приложения main
]

# Подключаем обработку медиафайлов при DEBUG=True (локальная разработка)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





