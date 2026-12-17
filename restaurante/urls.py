from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.lista_platos, name='lista_platos'),
    path('bebidas/', views.lista_bebidas, name='lista_bebidas'),
]
