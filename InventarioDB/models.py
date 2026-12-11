from django.db import models


class Dato(models.Model):
    nombre = models.CharField(max_length=100)
    valor = models.IntegerField()
 # Nuevo campo para el stock

    def __str__(self):
        return self.nombre
