from django.db import models

# Create your models here.

class Client(models.Model):
	fname = models.CharField("ФИО", max_length=300)
	phone = models.CharField("Телефон", max_length=20, unique=True)
	email = models.EmailField("Email", blank=True, null=True)
	orders = models.PositiveIntegerField("Количество заказов", default=0)

	def __str__(self):
		return self.fname

	class Meta:
		verbose_name = "Клиент"
		verbose_name_plural = "Клиенты"
		ordering = ['fname']