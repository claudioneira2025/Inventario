from django.contrib import admin
from django.shortcuts import redirect
from django.urls import include, path, reverse


_original_admin_login = admin.site.login


def admin_login_redirect(request, extra_context=None):
    """Redirige al login de administrador personalizado (sin mostrar el formulario de Django admin)."""
    if request.user.is_authenticated and request.user.is_superuser:
        return _original_admin_login(request, extra_context=extra_context)
    next_url = request.GET.get("next") or request.POST.get("next") or "/admin/"
    return redirect(f"{reverse('login_admin')}?next={next_url}")


admin.site.login = admin_login_redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("InventarioDB.urls")),
]
