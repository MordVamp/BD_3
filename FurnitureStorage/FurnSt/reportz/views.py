from django.shortcuts import render
from django.http import HttpResponse
from django.utils import timezone
from datetime import timedelta
from requsts.models import Request
from storage.models import Product
from workers.models import WorkMember
from clients.models import Client
import openpyxl
from openpyxl.styles import Font, Alignment
from collections import Counter
from workers.decorators import role_required
from django.contrib.auth.decorators import login_required

# Create your views here.

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def rep_dash(request):
	# Определяем период
	today = timezone.now().date()
	def_start = today - timedelta(days=365)
	start = request.GET.get('start', def_start)
	end = request.GET.get('end', today)
	try:
		start = timezone.datetime.strptime(start, '%Y-%m-%d').date()
		end = timezone.datetime.strptime(end, '%Y-%m-%d').date()
	except:
		start = def_start
		end = today
	# Заявки за период
	reqs_in_period = Request.objects.filter(created_at__range=[start, end]).select_related('client', 'manager')
	# Сумма и количество проданных товаров
	total_sum = 0
	product_counter = Counter()
	client_ids = set()
	for req in reqs_in_period:
		if req.client:
			client_ids.add(req.client.id)
		for item in req.products.all():
			qty = 1  # Здесь нужно взять из order_details, но пока упрощённо
			# В реальности парсим order_details или храним отдельно
			total_sum += item.ppu
			product_counter[item.name] += 1
	popular_product = product_counter.most_common(1)[0][0] if product_counter else "—"
	# Лучший сотрудник
	manager_counter = Counter()
	for req in reqs_in_period:
		if req.manager:
			manager_counter[req.manager.wfname] += 1
	top_manager = manager_counter.most_common(1)[0][0] if manager_counter else "—"
	# Новые клиенты за период
	new_clients_count = Client.objects.filter(id__in=client_ids).count()
	context = {
		'reqs_in_period': reqs_in_period,
		'start': start,
		'end_': end,
		'total_sum': total_sum,
		'sold_count': sum(product_counter.values()),
		'popular_product': popular_product,
		'top_manager': top_manager,
		'new_clients_count': new_clients_count,}
	return render(request, 'reportz/dashboard.html', context)

@role_required('Secret', 'Top_Secret', 'God')
@login_required
def export_rep(request):
	# Тот же логикой расчёта
	today = timezone.now().date()
	start = request.GET.get('start', today - timedelta(days=365))
	end = request.GET.get('end', today)
	try:
		start = timezone.datetime.strptime(start, '%Y-%m-%d').date()
		end = timezone.datetime.strptime(end, '%Y-%m-%d').date()
	except:
		start = today - timedelta(days=365)
		end = today
	reqs_in_period = Request.objects.filter(created_at__range=[start, end]).select_related('client', 'manager')
	# Создаём книгу Excel
	workbook = openpyxl.Workbook()
	sheet = workbook.active
	sheet.title = "Отчёт по заявкам"
	# Заголовки
	headers = ["№", "Клиент", "Менеджер", "Дата", "Товары", "Сумма"]
	for col_num, header in enumerate(headers, 1):
		cell = sheet.cell(row=1, column=col_num)
		cell.value = header
		cell.font = Font(bold=True)
		cell.alignment = Alignment(horizontal="center")
	# Данные
	total_sum = 0
	row_num = 2
	for req in reqs_in_period:
		# Просто берём сумму цен выбранных товаров
		items_sum = sum(p.ppu for p in req.products.all())
		total_sum += items_sum
		sheet.cell(row=row_num, column=1).value = req.get_formatted_number()
		sheet.cell(row=row_num, column=2).value = req.client.fname if req.client else "—"
		sheet.cell(row=row_num, column=3).value = req.manager.wfname if req.manager else "—"
		sheet.cell(row=row_num, column=4).value = req.created_at.strftime('%d.%m.%Y')
		sheet.cell(row=row_num, column=5).value = ", ".join([p.name for p in req.products.all()])
		sheet.cell(row=row_num, column=6).value = items_sum
		row_num += 1
	# Итог
	sheet.cell(row=row_num, column=5).value = "Итого:"
	sheet.cell(row=row_num, column=6).value = total_sum
	sheet.cell(row=row_num, column=6).font = Font(bold=True)
	# Автоширина
	for col in sheet.columns:
		max_length = 0
		column = col[0].column_letter
		for cell in col:
			try:
				if len(str(cell.value)) > max_length:
					max_length = len(str(cell.value))
			except:
				pass
		adjusted_width = min(max_length + 2, 50)
		sheet.column_dimensions[column].width = adjusted_width
	# Отправляем файл
	response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
	response['Content-Disposition'] = f'attachment; filename=report_{start}_to_{end}.xlsx'
	workbook.save(response)
	return response