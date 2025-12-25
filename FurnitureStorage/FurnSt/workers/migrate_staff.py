import os
import sys
sys.path.append(r'C:\FurnitureStorage\FurnSt')
os.environ['DJANGO_SETTINGS_MODULE'] = 'FurnSt.settings'

import django
django.setup()

from workers.models import WorkMember
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password



for member in WorkMember.objects.all():
	if member.username and not User.objects.filter(username=member.username).exists():
		user = User.objects.create_user(username=member.username, email=member.email, password=member.password_hint or 'temp1234')
	user.first_name = member.fname.split()[1] if len(member.fname.split()) > 1 else ''
	user.last_name = member.fname.split()[0]
	user.save()
	print(f"---Пользователь {user.username} был создан---")