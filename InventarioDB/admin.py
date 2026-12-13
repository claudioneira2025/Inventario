
from django.contrib import admin
from .models import Dato, Proveedor


@admin.register(Dato)
class DatoAdmin(admin.ModelAdmin):

    list_display = ('id', 'nombre', 'valor', 'stock')

    search_fields = ('nombre',)

    list_filter = ('stock',)

    ordering = ('nombre',)

    list_per_page = 10


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):

    list_display = ('id', 'nombre', 'telefono', 'correo')

    search_fields = ('nombre', 'telefono', 'correo')

    ordering = ('nombre',)

    list_per_page = 10
