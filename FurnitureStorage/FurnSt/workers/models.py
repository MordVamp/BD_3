from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class WorkMember(models.Model):
	wfname = models.CharField("ФИО", max_length=300)
	phone = models.CharField("Телефон", max_length=20, unique=True)
	email = models.EmailField("Email", blank=True, null=True)
	position = models.CharField("Должность", max_length=100)
	order_count = models.PositiveIntegerField("Количество заказов", default=0)
	username = models.CharField("Логин", max_length=150, blank=True, null=True)
	password_hint = models.CharField("Пароль (ПОКА ХРАНИТСЯ В ОТКРЫТОМ ВИДЕ!!!)", max_length=200, help_text="", blank=True, null=True)

	def __str__(self):
		return self.wfname

	class Meta:
		verbose_name = "Сотрудник"
		verbose_name_plural = "Сотрудники"
		ordering = ['wfname']

class UserProfile(models.Model):
	ROLES = [
		('Low', 'Кладовщик'),
		('Normal', 'Менеджер'),
		('Secret', 'Старший менеджер'),
		('Top_Secret', 'Администратор'),
		('God', 'Суперадмин'),
	]
	user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='userprofile')
	role = models.CharField("Роль", max_length=20, choices=ROLES, default='Low')

	def __str__(self):
		return f"{self.user.username} ({self.get_role_display()})"
	
	class Meta:
		verbose_name = "Профиль"
		verbose_name_plural = "Профили"