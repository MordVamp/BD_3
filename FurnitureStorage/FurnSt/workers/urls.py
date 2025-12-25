from django.urls import path
from . import views

app_name = 'workers'

urlpatterns = [
	path('', views.work_list, name='list'),
	path('add/', views.add_work, name='add'),
	path('<int:pk>/', views.work_detail, name='detail'),
	path('<int:pk>/edit/', views.edit_work, name='edit'),
	path('<int:pk>/delete/', views.delete_work, name='delete'),
	path('change-role/', views.change_role, name='change_role'),]