from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import WorkMember
from .forms import WorkForm
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.db.models import Count, Q
from workers.decorators import role_required
from django.http import JsonResponse
from django.contrib import messages

# Create your views here.

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def work_list(request):
	ws = WorkMember.objects.annotate(active_orders=Count('request', filter=Q(request__status='accepted') | Q(request__status='processing')))
	return render(request, 'workers/list.html', {'ws': ws})

@role_required('Top_Secret', 'God')
@login_required
def add_work(request):
	if request.method == 'POST':
		form = WorkForm(request.POST)
		if form.is_valid():
			last_name = form.cleaned_data['last_name']
			first_name = form.cleaned_data['first_name']
			middle_name = form.cleaned_data.get('middle_name', '')
			wfname = f"{last_name} {first_name} {middle_name}".strip()
			member = WorkMember(
				wfname=wfname,
				phone=form.cleaned_data['phone'],
				email=form.cleaned_data.get('email'),
				position=form.cleaned_data['position'],
				username=form.cleaned_data.get('username'),
				password_hint=form.cleaned_data.get('password_hint')
)
			member.save()
			username = form.cleaned_data.get('username')
			if username:
				if not User.objects.filter(username=username).exists():
					user = User.objects.create_user(username=form.cleaned_data['username'],email=member.email, password=form.cleaned_data.get('password_hint') or 'temp1234')
					user.first_name = first_name
					user.last_name = last_name
					user.save()
					print(f"Пользователь создан - {user.username}")
					user.userprofile.role = form.cleaned_data['role']
					user.userprofile.save()
				else:
					print(f"Пользователь - {user.username} - не был создан")
			return redirect('workers:list')
	else:
		form = WorkForm()
	return render(request, 'workers/form.html', {'form': form, 'title': 'Добавить сотрудника'})

@role_required('Top_Secret', 'God')
@login_required
def work_detail(request, pk):
	member = get_object_or_404(WorkMember, pk=pk)
	return render(request, 'workers/detail.html', {'member': member})

@role_required('Top_Secret', 'God')
@login_required
def edit_work(request, pk):
	member = get_object_or_404(WorkMember, pk=pk)
	old_username = member.username
	if request.method == 'POST':
		form = WorkForm(request.POST)
		if form.is_valid():
			last_name = form.cleaned_data['last_name']
			first_name = form.cleaned_data['first_name']
			middle_name = form.cleaned_data.get('middle_name', '')
			member.wfname = f"{last_name} {first_name} {middle_name}".strip()
			member.phone = form.cleaned_data['phone']
			member.email = form.cleaned_data.get('email')
			member.position = form.cleaned_data['position']
			#member.username = new_username
			member.password_hint = form.cleaned_data.get('password_hint')
			member.save()
			return redirect('workers:detail', pk=pk)
			try:
				user = User.objects.get(username=old_username)
				if old_username != new_username:
					user.username = new_username
				user.email = member.email
				user.first_name = first_name
				user.last_name = last_name
				if form.cleaned_data.get('password_hint'):
					user.set_password(form.cleaned_data['password_hint'])
				user.save()
				user.userprofile.role = form.cleaned_data['role']
				user.userprofile.save()
			except User.DoesNotExist:
				if new_username:
					user = User.objects.create_user(username=new_username, email=member.email, password=form.cleaned_data.get('password_hint') or 'temp1234')
					user.first_name = first_name
					user.last_name = last_name
					user.userprofile.role = form.cleaned_data['role']
					user.save()
	else:
		parts = member.wfname.split()
		last_name = parts[0] if len(parts) > 0 else ''
		first_name = parts[1] if len(parts) > 1 else ''
		middle_name = parts[2] if len(parts) > 2 else ''
		form = WorkForm(initial={
			'last_name': last_name,
			'first_name': first_name,
			'middle_name': middle_name,
			'phone': member.phone,
			'email': member.email,
			'position': member.position,
			'username': member.username,
			'password_hint': member.password_hint,
	})
	return render(request, 'workers/form.html', {'form': form, 'title': 'Редактировать сотрудника'})

@role_required('Top_Secret', 'God')
@login_required
def delete_work(request, pk):
	member = get_object_or_404(WorkMember, pk=pk)
	if request.method == 'POST':
		if member.username:
			try:
				User.objects.get(username=member.username).delete()
			except User.DoesNotExist:
				pass
		member.delete()
	return redirect('workers:list')

@login_required
def change_role(request):
	if request.method == 'POST' and request.user.userprofile.role == 'God':
		user_id = request.POST.get('user_id')
		new_role = request.POST.get('new_role')
		try:
			target_user = User.objects.get(id=user_id)
			target_user.userprofile.role = new_role
			target_user.userprofile.save()
			messages.success(request, f"Роль {target_user.username} изменена на {target_user.userprofile.get_role_display()}")
		except User.DoesNotExist:
			messages.error(request, "Пользователь не найден")
	return redirect('workers:list')