from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
	class Meta:
		model = Product
		fields = [
			'name',
 			'descr',
  			'ppu',
			'in_stock',
 			'sold',
			'lsup_size',
]
		labels = {
 			'name': 'Наименование',
			'descr': 'Описание',
			'ppu': 'Цена за единицу',
 			'in_stock': 'Количество на складе',
  			'sold': 'Продано единиц',
			'lsup_size': 'Размер партии поставки',
}
		widgets = {
			'descr': forms.Textarea(attrs={'rows': 3}),
}