from django.db import models


class Plato(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Bebida(models.Model):
    nombre = models.CharField(max_length=80)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    es_alcoholica = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre
