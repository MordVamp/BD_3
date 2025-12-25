from django.urls import path
from . import views

app_name = 'reportz'

urlpatterns = [
	path('', views.rep_dash, name='dashboard'),
	path('export/', views.export_rep, name='export'),]