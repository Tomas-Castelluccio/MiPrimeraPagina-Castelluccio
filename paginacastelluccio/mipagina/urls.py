from django.urls import path
from . import views

app_name = 'mipagina'

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home_alias'),
]
