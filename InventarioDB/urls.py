from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", views.lista, name="lista"),
    path("crear/", views.crear, name="crear"),
    path("editar/<int:id>/", views.editar, name="editar"),
    path("eliminar/<int:id>/", views.eliminar, name="eliminar"),
    path("login/", auth_views.LoginView.as_view(template_name="InventarioDB/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),                                    # paso 10
    path("registro/", views.registro, name="registro"),           # paso 10
]