from django.shortcuts import render
from .models import Plato, Bebida


def lista_platos(request):
    platos = Plato.objects.all()
    return render(request, 'lista_platos.html', {'platos': platos})


def lista_bebidas(request):
    bebidas = Bebida.objects.all()
    return render(request, 'lista_bebidas.html', {'bebidas': bebidas})
