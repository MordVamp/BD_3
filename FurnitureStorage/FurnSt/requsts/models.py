from django.db import models
from storage.models import Product
from clients.models import Client
from workers.models import WorkMember

# Create your models here.

def get_default_client_name():
	return "Клиент удалён"

def get_default_manager_name():
	return "Сотрудник удалён"

class Request(models.Model):
	STATUS_CHOICES = [
		('accepted', 'Принята'),
		('processing', 'В обработке'),
		('closed', 'закрыта'),
	]

	client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Клиент")
	products = models.ManyToManyField(Product, verbose_name="Заказ")
	created_at = models.DateField("Дата создания", help_text="Формат: ДД-ММ-ГГГГ")
	manager = models.ForeignKey(WorkMember, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Менеджер")
	status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='accepted')
	comment = models.TextField("Коментарий", blank=True, null=True)
	order_details = models.TextField("Детали заказа",blank=True, null=True)
	client_name_snapshot = models.CharField("Имя клиента", max_length=300, default=get_default_client_name)
	manager_name_snapshot = models.CharField("Менеджер", max_length=300, default=get_default_manager_name)
	
	def get_formatted_number(self):
		return f"{self.id:010d}"

	def __str__(self):
		return f"Заявка #{self.get_formatted_number()} от {self.client.fname}"

	class Meta:
		verbose_name = "Заявка"
		verbose_name_plural = "Заявки"
		ordering = ['-status', '-created_at']