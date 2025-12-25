from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.

def login_page(request):
	if request.method == 'POST':
		form = AuthenticationForm(request, data=request.POST)
		if form.is_valid():
			username = form.cleaned_data.get('username')
			password = form.cleaned_data.get('password')
			user = authenticate(username=username, password=password)
			if user is not None:
				login(request, user)
				messages.success(request, f"Добро пожаловать, {username}!")
				return redirect('reg:placeholder')
			else:
				messages.error(request, "Неверное имя пользователя или пароль.")
		else:
			messages.error(request, "Некорректные данные!!!")
	else:
		form = AuthenticationForm()
	return render(request, 'reg/login.html', {'form': form})

def logout_page(request):
	logout(request)
	messages.info(request, "Вы вышли из системы")
	return redirect('reg:login')

def signup(request):
	if request.method == 'POST':
		username = request.POST.get('username')
		password1 = request.POST.get('password1')
		password2 = request.POST.get('password2')
		if password1 != password2:
			messages.error(request, "Введённые пароли не совпадают!")
		elif User.objects.filter(username=username).exists():
			messages.error(request, "Пользователь с таким именем уже существует")
		else:
			user = User.objects.create_user(username=username, password=password1)
			user.save()
			messages.success(request, "Вы успешно зарегестрировались")
			return redirect('reg:login')
	return render(request, 'reg/signup.html')

@login_required
def placeholder(request):
	return render(request, 'reg/placeholder.html')