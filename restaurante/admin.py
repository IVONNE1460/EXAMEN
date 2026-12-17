from django.contrib import admin
from .models import Plato, Bebida


@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible')
    search_fields = ('nombre',)


@admin.register(Bebida)
class BebidaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'es_alcoholica')
