from django.urls import path
from . import views

app_name = 'requsts'

urlpatterns = [
    path('', views.reqs_list, name='list'),
    path('add/', views.add_req, name='add'),
    path('<int:pk>/', views.req_det, name='detail'),
    path('<int:pk>/edit-comment/', views.edit_comment, name='edit_comment'),
]