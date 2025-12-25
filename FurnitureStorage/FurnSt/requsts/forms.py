from django import forms
from .models import Request
from storage.models import Product
from clients.models import Client
from workers.models import WorkMember

class RequestForm(forms.ModelForm):
	selected_products = forms.MultipleChoiceField(choices=[], widget=forms.CheckboxSelectMultiple, required=False, label="Выберите товар(ы)")
	client = forms.ModelChoiceField(queryset=Client.objects.all().order_by('fname'), label="Клиент", empty_label="Выберите клиента")
	manager = forms.ModelChoiceField(queryset=WorkMember.objects.all().order_by('wfname'), label="Менеджер", empty_label="Выберите менеджера")
	class Meta:
		model = Request
		fields = [
			'client',
			'created_at',
			'manager',
			'status',
			'comment',
			'order_details'
]
		widgets = {
			'created_at': forms.DateInput(attrs={'type': 'date'}),
			'comment': forms.Textarea(attrs={'rows': 3}),
			'order_details': forms.Textarea(attrs={
				'rows': 3,
				'placeholder':''})
}
		labels = {
			'client': 'Имя клиента',
			'created_at': 'Дата создания',
			'manager': 'Имя менеджера',
			'status': 'Статус',
			'comment': 'Комментарий',
			'order_details': 'Детали заказа'
}

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		products = Product.objects.all()
		choices = []
		for p in products:
			display = f"{p.name} — {p.ppu} Руб. | На складе: {p.in_stock}"
			choices.append((p.pk, display))
		self.fields['selected_products'].choices = choices
		if self.instance.pk:
			self.fields['selected_products'].initial = self.instance.products.values_list('pk', flat=True)
		if self.instance.pk and hasattr(self.instance, '_client_obj'):
			self.fields['client'].initial = self.instance._client_obj

	def save(self, commit=True):
		print("До super().save():")
		print("cleaned_data['client'] =", self.cleaned_data.get('client'))

		instance = super().save(commit=False)

		print("instance.client после super().save(commit=False) =", instance.client)
		
		selected_client = self.cleaned_data.get('client')
		if 'client' in self.cleaned_data:
			instance.client = self.cleaned_data['client']
		if selected_client:
			instance.client_name = selected_client.fname
			instance._client_obj = selected_client
		if instance.client:
			instance.client_name_snapshot = instance.client.fname
			instance.client_name = instance.client.fname
		if instance.manager:
			instance.manager_name_snapshot = instance.manager.wfname
			instance.manager_name = instance.manager.wfname
		print("instance.client перед сохранением =", instance.client)
		if commit:
			instance.save()
			instance.products.clear()
			selected_pks = self.cleaned_data.get('selected_products', [])
			instance.products.add(*[int(pk) for pk in selected_pks])
			print("Заявка сохранена с client.pk =", instance.client.pk if instance.client else None)
		return instance

class CommentForm(forms.ModelForm):
	class Meta:
		model = Request
		fields = ['comment']
		widgets = {
			'comment': forms.Textarea(attrs={
				'rows': 3,
				'placeholder': 'Редактируемый комментарий...'})
}
		labels = {
			'comment': 'Комментарий'
}