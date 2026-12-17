from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from restaurante import views  # <-- Cambia TU_APP por el nombre real de la carpeta de tu app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/menu/', permanent=False)),
    path('menu/', views.lista_platos, name='lista_platos'),
    path('bebidas/', views.lista_bebidas, name='lista_bebidas'),
]
