from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product
from .forms import ProductForm
from django.utils import timezone
from workers.decorators import role_required

# Create your views here.

@role_required('Low', 'Normal','Secret', 'Top_Secret', 'God')
@login_required
def storage_list(request):
	products = Product.objects.all()
	return render(request, 'storage/list.html', {'products': products})

@role_required('Low','Normal','Secret', 'Top_Secret', 'God')
@login_required
def add_product(request):
	if request.method == 'POST':
		print("POST data:", request.POST)
		form = ProductForm(request.POST)
		if form.is_valid():
			product = form.save(commit=False)
			product.last_sup = timezone.now().date()
			product.save()
			print("Товар успешно добавлен:", product.name)
			return redirect('storage:list')
		else:
			print("Ошибки формы:", form.errors)
	else:
		form = ProductForm()
	return render(request, 'storage/form.html', {'form': form, 'title': 'Добавить товар'})

@role_required('Low','Normal','Secret', 'Top_Secret', 'God')
@login_required
def delete_product(request, pk):
	product = get_object_or_404(Product, pk=pk)
	if request.method == 'POST':
		product.delete()
	return redirect('storage:list')