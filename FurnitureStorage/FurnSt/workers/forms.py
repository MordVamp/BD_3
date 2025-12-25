from django import forms
from .models import WorkMember
from django.contrib.auth.models import User

class WorkForm(forms.Form):
	last_name = forms.CharField(label="Фамилия", max_length=100)
	first_name = forms.CharField(label="Имя", max_length=100)
	middle_name = forms.CharField(label="Отчество", max_length=100, required=False)
	phone = forms.CharField(label="Телефон", max_length=20)
	email = forms.EmailField(label="Email", required=False)
	position = forms.CharField(label="Должность", max_length=100)
	username = forms.CharField(label="Логин", max_length=150, required=False)
	password_hint = forms.CharField(label="Пароль", widget=forms.TextInput(attrs={'placeholder': 'Например: Хранится в менеджере паролей'}),required=False)
	role = forms.ChoiceField(label="Роль в системе", choices=[
		('Low', 'Кладовщик'),
		('Normal', 'Менеджер'),
		('Secret', 'Старший менеджер'),
		('Top_Secret', 'Администратор'),
		('God', 'Суперадмин'),],
		help_text="Определяет права доступа к модулям")

def __init__(self, *args, **kwargs):
	super().__init__(*args, **kwargs)
	self.label_suffix = ""