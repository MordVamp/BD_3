from django.urls import path
from . import views

app_name = 'storage'

urlpatterns = [
	path('', views.storage_list, name='list'),
	path('add/', views.add_product, name='add'),
	path('delete/<int:pk>/', views.delete_product, name='delete'),
]