from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Client
from .forms import ClientForm
from workers.decorators import role_required

# Create your views here.

@role_required('Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def clients_list(request):
	clients = Client.objects.all()
	return render(request, 'clients/list.html', {'clients': clients})

@role_required('Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def add_client(request):
	if request.method == 'POST':
		form = ClientForm(request.POST)
		if form.is_valid():
			last_name = form.cleaned_data['last_name']
			first_name = form.cleaned_data['first_name']
			middle_name = form.cleaned_data.get('middle_name', '')
			fname = f"{last_name} {first_name} {middle_name}".strip()
			client = Client(fname=fname, phone=form.cleaned_data['phone'],email=form.cleaned_data.get('email'))
			client.save()
			return redirect('clients:list')
	else:
		form = ClientForm()
	return render(request, 'clients/form.html', {'form': form, 'title': 'Добавить клиента'})

@role_required('Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def client_detail(request, pk):
	client = get_object_or_404(Client, pk=pk)
	return render(request, 'clients/detail.html', {'client': client})

@role_required('Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def edit_client(request, pk):
	client = get_object_or_404(Client, pk=pk)
	if request.method == 'POST':
		form = ClientForm(request.POST)
		if form.is_valid():
			last_name = form.cleaned_data['last_name']
			first_name = form.cleaned_data['first_name']
			middle_name = form.cleaned_data.get('middle_name', '')
			client.fname = f"{last_name} {first_name} {middle_name}".strip()
			client.phone = form.cleaned_data['phone']
			client.email = form.cleaned_data.get('email')
			client.save()
			return redirect('clients:detail', pk=pk)
	else:
		parts = client.fname.split()
		last_name = parts[0] if len(parts) > 0 else ''
		first_name = parts[1] if len(parts) > 1 else ''
		middle_name = parts[2] if len(parts) > 2 else ''
		form = ClientForm(initial={
			'last_name': last_name,
			'first_name': first_name,
			'middle_name': middle_name,
			'phone': client.phone,
			'email': client.email,})
	return render(request, 'clients/form.html', {'form': form, 'title': 'Редактировать клиента'})

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def delete_client(request, pk):
	client = get_object_or_404(Client, pk=pk)
	if request.method == 'POST':
		client.delete()
	return redirect('clients:list')