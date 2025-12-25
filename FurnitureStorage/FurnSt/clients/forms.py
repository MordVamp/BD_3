from django import forms

class ClientForm(forms.Form):
	last_name = forms.CharField(label="Фамилия", max_length=100)
	first_name = forms.CharField(label="Имя", max_length=100)
	middle_name = forms.CharField(label="Отчество", max_length=100, required=False)
	phone = forms.CharField(label="Телефон", max_length=20)
	email = forms.EmailField(label="Email", required=False)

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.label_suffix = ""