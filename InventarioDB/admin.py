from django.contrib import admin
from .models import Dato, Proveedor


@admin.register(Dato)
class DatoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'valor', 'stock')


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'telefono', 'correo')