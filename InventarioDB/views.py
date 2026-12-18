from django.shortcuts import redirect, render

from .models import Dato, Proveedor



from django.contrib.auth import login

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth.decorators import login_required, user_passes_test

from django.contrib.auth.views import LoginView

from rest_framework import viewsets



from .serializers import DatoSerializer, ProveedorSerializer



from django.db.models import Sum





def es_administrador(user):

    return user.is_superuser





class UsuarioLoginView(LoginView):

    template_name = "InventarioDB/login.html"

    redirect_authenticated_user = False



    def dispatch(self, request, *args, **kwargs):

        if request.user.is_authenticated and not request.user.is_superuser:

            return redirect("lista")

        return super().dispatch(request, *args, **kwargs)



    def form_valid(self, form):

        user = form.get_user()

        if user.is_superuser:

            form.add_error(None, "Los administradores deben ingresar por el acceso de administrador.")

            return self.form_invalid(form)

        return super().form_valid(form)





class AdminLoginView(LoginView):

    template_name = "InventarioDB/login_admin.html"

    redirect_authenticated_user = False



    def dispatch(self, request, *args, **kwargs):

        if request.user.is_authenticated and request.user.is_superuser:

            return redirect("lista")

        return super().dispatch(request, *args, **kwargs)



    def form_valid(self, form):

        user = form.get_user()

        if not user.is_superuser:

            form.add_error(None, "Esta cuenta no tiene permisos de administrador.")

            return self.form_invalid(form)

        return super().form_valid(form)





@login_required(login_url="login")
def lista(request):
    datos = Dato.objects.all()
    proveedores = Proveedor.objects.all()

    total_stock = Dato.objects.aggregate(total=Sum("stock"))["total"] or 0

    contexto = {
        "datos": datos,
        "total": datos.count(),
        "total_stock": total_stock,
        "proveedores": proveedores,
    }

    return render(request, "InventarioDB/lista.html", contexto)





# C - Crear

@login_required(login_url="login")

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





# U - Actualizar

@login_required(login_url="login")

@user_passes_test(es_administrador)

def editar(request, id):

    dato = Dato.objects.get(id=id)

    if request.method == "POST":

        dato.nombre = request.POST["nombre"]

        dato.valor = request.POST["valor"]

        dato.stock = request.POST["stock"]

        dato.save()

        return redirect("lista")

    return render(request, "InventarioDB/editar.html", {"dato": dato})





# D - Eliminar

@login_required(login_url="login")

@user_passes_test(es_administrador)

def eliminar(request, id):

    dato = Dato.objects.get(id=id)

    if request.method == "POST":

        dato.delete()

        return redirect("lista")

    return render(request, "InventarioDB/eliminar.html", {"dato": dato})





# --- Proveedores (solo administrador) ---
@login_required(login_url="login")
@user_passes_test(es_administrador)
def crear_proveedor(request):
    if request.method == "POST":
        Proveedor.objects.create(
            nombre=request.POST["nombre"],
            telefono=request.POST["telefono"],
            correo=request.POST["correo"],
        )
        return redirect("lista")
    return render(request, "InventarioDB/crear_proveedor.html")


@login_required(login_url="login")
@user_passes_test(es_administrador)
def editar_proveedor(request, id):
    proveedor = Proveedor.objects.get(id=id)
    if request.method == "POST":
        proveedor.nombre = request.POST["nombre"]
        proveedor.telefono = request.POST["telefono"]
        proveedor.correo = request.POST["correo"]
        proveedor.save()
        return redirect("lista")
    return render(request, "InventarioDB/editar_proveedor.html", {"proveedor": proveedor})


@login_required(login_url="login")
@user_passes_test(es_administrador)
def eliminar_proveedor(request, id):
    proveedor = Proveedor.objects.get(id=id)
    if request.method == "POST":
        proveedor.delete()
        return redirect("lista")
    return render(request, "InventarioDB/eliminar_proveedor.html", {"proveedor": proveedor})


# Crear cuenta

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

# API (JSON) - misma tabla, para programas
class DatoViewSet(viewsets.ModelViewSet):
    queryset = Dato.objects.all()
    serializer_class = DatoSerializer


class ProveedorViewSet(viewsets.ModelViewSet):
    queryset = Proveedor.objects.all()
    serializer_class = ProveedorSerializer
