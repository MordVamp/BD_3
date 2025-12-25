# fix_profiles.py
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'FurnSt.settings')

import django
django.setup()

from django.contrib.auth.models import User
from workers.models import UserProfile

print("Поиск пользователей без профиля...")

for user in User.objects.all():
    profile, created = UserProfile.objects.get_or_create(
        user=user,
        defaults={'role': 'Normal'}  # Можно изменить на 'Low' или другую роль по умолчанию
    )
    if created:
        print(f"✅ Создан профиль для: {user.username} (роль: {profile.get_role_display()})")
    else:
        print(f"ℹ️ Профиль уже есть: {user.username}")

print("Готово!")