from django.db import models

# Create your models here.

class Product(models.Model):
	name = models.CharField("Наименование", max_length=200)
	descr = models.TextField("Описание", blank=True, null=True)
	ppu = models.DecimalField("Цена за единицу", max_digits=10, decimal_places=2)
	in_stock = models.PositiveIntegerField("Количество на складе")
	sold = models.PositiveIntegerField("Продано единиц", default=0)
	last_sup = models.DateField("Дата последней поставки", auto_now_add=False)
	lsup_size = models.PositiveIntegerField("Размер партии поставки")
	def __str__(self):
		return self.name
	class Meta:
		verbose_name = "Товар"
		verbose_name_plural = "Товары"
		ordering = ['name']