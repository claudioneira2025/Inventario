from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views
from django.contrib.auth import views as auth_views

router = DefaultRouter()
router.register("datos", views.DatoViewSet)
router.register("proveedores", views.ProveedorViewSet)

urlpatterns = [
    path("", views.lista, name="lista"),
    path("crear/", views.crear, name="crear"),
    path("editar/<int:id>/", views.editar, name="editar"),
    path("eliminar/<int:id>/", views.eliminar, name="eliminar"),
    path("login/", views.UsuarioLoginView.as_view(), name="login"),
    path("login/admin/", views.AdminLoginView.as_view(), name="login_admin"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("registro/", views.registro, name="registro"),
    path("proveedores/crear/", views.crear_proveedor, name="crear_proveedor"),
    path("proveedores/editar/<int:id>/", views.editar_proveedor, name="editar_proveedor"),
    path("proveedores/eliminar/<int:id>/", views.eliminar_proveedor, name="eliminar_proveedor"),
    path("api/", include(router.urls)),
]
