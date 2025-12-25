from django.urls import path
from . import views

app_name = 'reg'

urlpatterns = [
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('signup/', views.signup, name='signup'),
    path('placeholder/', views.placeholder, name='placeholder'),
]