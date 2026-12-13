from django.shortcuts import redirect, render
from .models import Dato

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required, user_passes_test

# R · Leer: muestra todos los datos de la tabla
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

def es_administrador(user):
    return user.is_superuser


@login_required(login_url='login')
def lista(request):
    datos = Dato.objects.all()

    total_stock = Dato.objects.aggregate(
        total=Sum('stock')
    )['total'] or 0

    contexto = {
        "datos": datos,
        "total": datos.count(),
        "total_stock": total_stock,
    }

    return render(request, "InventarioDB/lista.html", contexto)

# C · Crear: muestra el formulario y, al enviarlo, guarda un dato nuevo
@login_required(login_url='login')
@user_passes_test(es_administrador)
def crear(request):
    if request.method == "POST":
        Dato.objects.create(
            nombre=request.POST["nombre"],
            valor=request.POST["valor"],
            stock=request.POST["stock"],
        )
        return redirect("lista")
    return render(request, "InventarioDB/crear.html")

# U · Actualizar: muestra el formulario con el dato y, al enviarlo, guarda los cambios
@login_required(login_url='login')
@user_passes_test(es_administrador)
def editar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.nombre = request.POST["nombre"]
        dato.valor = request.POST["valor"]
        dato.stock = request.POST["stock"]  # Actualiza el valor del stock
        dato.save()
        return redirect("lista")
    return render(request, "InventarioDB/editar.html", {"dato": dato})

# D · Eliminar: pide confirmación y, al confirmar, borra el dato
@login_required(login_url='login')
@user_passes_test(es_administrador)
def eliminar(request, id):
    dato = Dato.objects.get(id=id)
    if request.method == "POST":
        dato.delete()
        return redirect("lista")
    return render(request, "InventarioDB/eliminar.html", {"dato": dato})


# Paso 10 · Crear cuenta
def registro(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect("lista")
    else:
        form = UserCreationForm()
    return render(request, "InventarioDB/registro.html", {"form": form})