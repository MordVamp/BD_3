from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Request
from .forms import RequestForm, CommentForm
from storage.models import Product
from workers.decorators import role_required

# Create your views here.

@role_required('Low', 'Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def reqs_list(req):
	reqs = Request.objects.all()
	print("Количество заявок:", reqs.count())
	return render(req, 'requsts/list.html', {'reqs': reqs})

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def add_req(req):
	all_products = Product.objects.all()
	if req.method == 'POST':
		form = RequestForm(req.POST)
		if form.is_valid():
			instance = form.save(commit=False)
			order_lines = []
			total_sum = 0
			product_updates = []
			for product in all_products:
				if str(product.pk) in req.POST.getlist('selected_products'):
					qty = req.POST.get(f'quantity_{product.pk}')
					qty = int(qty) if qty and qty.isdigit() else 1
					total_price = product.ppu * qty
					total_sum += total_price
					order_lines.append(f"{product.name} — {qty} шт, итого {total_price:,.0f} ₽")
					product_updates.append({'product': product, 'quantity': qty})
			instance.order_details = "\n".join(order_lines)
			if total_sum > 0:
				instance.order_details += f"\n\nОбщая сумма: {total_sum:,.0f} ₽"
			instance.save()
			for update in product_updates:
				product = update['product']
				qty = update['quantity']
				if product.in_stock >= qty:
					product.in_stock -= qty
				elif product.in_stock < qty:
					messages.error(req, f"Недостаточно товара '{product.name}' на складе.")
					product.in_stock = 0
					return render('requsts:form')
				else:
					print(f"views.py add_req ERROR")
				product.sold += qty
				product.save()
			if instance.manager:
				instance.manager.order_count += 1
				instance.manager.save()
			return redirect('requsts:list')
	else:
		form = RequestForm()
	return render(req, 'requsts/form.html', {'form': form, 'title': 'Создать заявку', 'all_products': all_products,})

@role_required('Low', 'Normal', 'Secret', 'Top_Secret', 'God')
@login_required
def req_det(req, pk):
	r = get_object_or_404(Request, pk=pk)
	form = CommentForm(instance=r)
	return render(req, 'requsts/detail.html', {'req': r, 'form': form})

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def edit_comment(req, pk):
	r = get_object_or_404(Request, pk=pk)
	if req.method == 'POST':
		form = CommentForm(req.POST, instance=r)
		if form.is_valid():
			form.save()
			return redirect('requsts:detail', pk=pk)
	return redirect('requsts:list')