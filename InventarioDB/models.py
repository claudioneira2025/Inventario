from django.db import models


class Dato(models.Model):
    nombre = models.CharField(max_length=100)
    valor = models.IntegerField()
    stock = models.IntegerField()


    def __str__(self):
        return self.nombre


class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"

    def __str__(self):
        return self.nombre