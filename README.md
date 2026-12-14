# InventarioDB

Aplicación web de gestión de inventario desarrollada con **Django 5.2** y **TiDB Cloud** (MySQL compatible). Permite administrar productos (nombre, precio y stock), gestionar proveedores y controlar el acceso mediante autenticación de usuarios.

El proyecto fue construido como ejercicio práctico del patrón **CRUD** (Crear, Leer, Actualizar, Eliminar), con una interfaz propia en español y un panel de administración de Django personalizado.

---

## Tabla de contenidos

- [Características](#características)
- [Tecnologías](#tecnologías)
- [Requisitos](#requisitos)
- [Instalación rápida](#instalación-rápida)
- [Variables de entorno](#variables-de-entorno)
- [Base de datos (TiDB Cloud)](#base-de-datos-tidb-cloud)
- [Uso de la aplicación](#uso-de-la-aplicación)
- [Rutas de la aplicación](#rutas-de-la-aplicación)
- [Modelos de datos](#modelos-de-datos)
- [Permisos y roles](#permisos-y-roles)
- [Panel de administración](#panel-de-administración)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Comandos útiles](#comandos-útiles)
- [Ramas del repositorio](#ramas-del-repositorio)
- [Solución de problemas](#solución-de-problemas)
- [Seguridad](#seguridad)

---

## Características

- **Listado de inventario** con total de productos y suma de stock.
- **Crear productos** desde un formulario con validación (`nombre`, `valor`, `stock`).
- **Editar productos** existentes.
- **Eliminar productos** con pantalla de confirmación.
- **Autenticación de usuarios**: inicio de sesión, cierre de sesión y registro.
- **Control de permisos**: solo los superusuarios pueden crear, editar o eliminar productos.
- **Gestión de proveedores** (nombre, teléfono y correo) desde el admin.
- **Panel de administración** de Django con búsqueda, filtros, orden y paginación.
- **Interfaz en español** (zona horaria `America/Santiago`, idioma `es-cl`).
- **Credenciales protegidas**: la `SECRET_KEY` y los datos de TiDB se leen desde `.env`.

---

## Tecnologías

| Componente | Versión / Detalle |
|---|---|
| Python | 3.12 o superior |
| Django | 5.2.20 |
| Base de datos | TiDB Cloud (driver `django-tidb`) |
| Conector MySQL | `PyMySQL` 1.2.4 |
| Certificados SSL | `certifi` 2026.11.20 |
| Variables de entorno | `python-dotenv` 1.2.4 |
| Frontend | Plantillas Django + HTML/CSS (sin framework) |

---

## Requisitos

- Python 3.12 o superior.
- Acceso a una instancia de TiDB Cloud (o un servidor MySQL compatible).
- Git (opcional, para clonar el repositorio).

---

## Instalación rápida

```bash
# 1. Clonar el repositorio
git clone https://github.com/claudioneira2025/Inventario.git
cd Inventario

# 2. Crear y activar el entorno virtual
python -m venv venv

# Windows (PowerShell / CMD)
venv\Scripts\activate
# Linux / macOS
# source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear el archivo .env a partir del ejemplo
copy .env.example .env        # Windows
# cp .env.example .env        # Linux / macOS

# 5. Editar .env con tu SECRET_KEY y credenciales de TiDB

# 6. Aplicar migraciones
python manage.py migrate

# 7. Crear un superusuario (necesario para crear/editar/eliminar)
python manage.py createsuperuser

# 8. Levantar el servidor de desarrollo
python manage.py runserver
```

La aplicación queda disponible en <http://127.0.0.1:8000/> y el panel de administración en <http://127.0.0.1:8000/admin/>.

---

## Variables de entorno

El archivo `.env` **no se sube al repositorio** (está en `.gitignore`). Se genera a partir de `.env.example`:

| Variable | Obligatoria | Descripción |
|---|---|---|
| `DJANGO_SECRET_KEY` | Sí | Clave secreta de Django. Si falta, la aplicación no inicia. |
| `TIDB_NAME` | No | Nombre de la base de datos (por defecto `InventarioDB`). |
| `TIDB_USER` | Sí | Usuario de TiDB (incluye el prefijo, p. ej. `xxxxx.root`). |
| `TIDB_PASSWORD` | Sí | Contraseña del usuario de TiDB. |
| `TIDB_HOST` | No | Host del clúster (por defecto `gateway01.ap-northeast-1.prod.aws.tidbcloud.com`). |
| `TIDB_PORT` | No | Puerto de conexión (por defecto `4000`). |

Ejemplo de `.env`:

```env
DJANGO_SECRET_KEY=django-insecure-cambia-esta-clave
TIDB_NAME=InventarioDB
TIDB_USER=tu-usuario.root
TIDB_PASSWORD=tu-contrasena
TIDB_HOST=gateway01.ap-northeast-1.prod.aws.tidbcloud.com
TIDB_PORT=4000
```

> Puedes generar una `SECRET_KEY` segura con:
> `python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"`

---

## Base de datos (TiDB Cloud)

La conexión se configura en `config/settings.py` mediante variables de entorno y utiliza **SSL obligatorio** con el bundle de certificados de `certifi`:

```python
DATABASES = {
    "default": {
        "ENGINE": "django_tidb",
        "NAME": os.environ.get("TIDB_NAME", "InventarioDB"),
        "USER": os.environ.get("TIDB_USER", ""),
        "PASSWORD": os.environ.get("TIDB_PASSWORD", ""),
        "HOST": os.environ.get("TIDB_HOST", "..." ),
        "PORT": int(os.environ.get("TIDB_PORT", "4000")),
        "OPTIONS": {
            "ssl": {"ca": certifi.where(), "check_hostname": True},
        },
    },
}
```

Pasos para obtener las credenciales:

1. Ingresa a [TiDB Cloud](https://tidbcloud.com/) y abre tu clúster.
2. Presiona **Connect** y selecciona el driver **Django / MySQL**.
3. Copia host, puerto, usuario y contraseña en tu `.env`.

> La configuración de SQLite queda comentada en `settings.py` por si necesitas un entorno local sin nube.

### Migraciones incluidas

| Migración | Contenido |
|---|---|
| `0001_initial` | Modelo `Dato` (nombre, valor). |
| `0002_dato_stock` | Agrega el campo `stock` a `Dato`. |
| `0003_proveedor` | Modelo `Proveedor` (nombre, teléfono, correo). |

---

## Uso de la aplicación

1. Abre <http://127.0.0.1:8000/>; serás redirigido a **Iniciar sesión**.
2. Si no tienes cuenta, usa **Registrarse** (`/registro/`), que crea el usuario e inicia sesión automáticamente.
3. En la pantalla principal verás el listado de productos, el total de registros y la suma de stock.
4. Con un usuario **superusuario** aparecen las acciones **Crear**, **Editar** y **Eliminar**.
5. Para cerrar sesión, usa el enlace **Salir** del menú.

---

## Rutas de la aplicación

| Ruta | Nombre | Vista | Permiso |
|---|---|---|---|
| `/` | `lista` | Listado de productos | Usuario autenticado |
| `/crear/` | `crear` | Formulario de alta | Solo superusuario |
| `/editar/<id>/` | `editar` | Formulario de edición | Solo superusuario |
| `/eliminar/<id>/` | `eliminar` | Confirmación de borrado | Solo superusuario |
| `/login/` | `login` | Inicio de sesión | Público |
| `/logout/` | `logout` | Cierre de sesión | Usuario autenticado |
| `/registro/` | `registro` | Crear cuenta | Público |
| `/admin/` | — | Panel de administración | Staff / superusuario |

Configuración de autenticación en `settings.py`:

```python
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "lista"
LOGOUT_REDIRECT_URL = "lista"
```

---

## Modelos de datos

### `Dato` (productos del inventario)

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | `BigAutoField` | Identificador automático. |
| `nombre` | `CharField(100)` | Nombre del producto. |
| `valor` | `IntegerField` | Precio del producto. |
| `stock` | `IntegerField` | Unidades disponibles. |

### `Proveedor`

| Campo | Tipo | Descripción |
|---|---|---|
| `id` | `BigAutoField` | Identificador automático. |
| `nombre` | `CharField(100)` | Nombre del proveedor. |
| `telefono` | `CharField(20)` | Teléfono de contacto. |
| `correo` | `EmailField` | Correo electrónico. |

---

## Permisos y roles

| Acción | Anónimo | Usuario | Superusuario |
|---|---|---|---|
| Ver listado | ❌ (redirige a login) | ✅ | ✅ |
| Crear producto | ❌ | ❌ | ✅ |
| Editar producto | ❌ | ❌ | ✅ |
| Eliminar producto | ❌ | ❌ | ✅ |
| Acceder al admin | ❌ | ❌ | ✅ |

La regla se implementa con `@login_required` y `@user_passes_test(es_administrador)`, donde `es_administrador` verifica `user.is_superuser`.

Para habilitar la creación/edición/eliminación a un usuario:

```bash
python manage.py createsuperuser
# o, para un usuario existente, desde el admin: /admin/auth/user/
# marcando "Superuser status"
```

---

## Panel de administración

- **Productos (`Dato`)**: columnas `id`, `nombre`, `valor`, `stock`; búsqueda por nombre, filtro por stock, orden alfabético y 10 registros por página.
- **Proveedores (`Proveedor`)**: columnas `id`, `nombre`, `telefono`, `correo`; búsqueda por nombre/teléfono/correo, orden alfabético y 10 registros por página.

Personalización en `InventarioDB/admin.py` mediante clases `ModelAdmin`.

---

## Estructura del proyecto

```
InventarioDB/
├── config/                        # Configuración del proyecto Django
│   ├── settings.py                # Ajustes, BD, i18n, auth, .env
│   ├── urls.py                    # URLs raíz (admin + app)
│   ├── asgi.py / wsgi.py          # Puntos de entrada ASGI/WSGI
│   └── __init__.py                # Inicializa PyMySQL como MySQLdb
│
├── InventarioDB/                  # Aplicación de inventario
│   ├── models.py                  # Modelos Dato y Proveedor
│   ├── views.py                   # Vistas CRUD + registro
│   ├── urls.py                    # Rutas de la app
│   ├── admin.py                   # Configuración del admin
│   ├── migrations/                # Migraciones de la base de datos
│   │   ├── 0001_initial.py
│   │   ├── 0002_dato_stock.py
│   │   └── 0003_proveedor.py
│   └── templates/InventarioDB/    # Plantillas HTML
│       ├── base.html              # Layout general y estilos
│       ├── lista.html             # Listado de inventario
│       ├── crear.html             # Alta de producto
│       ├── editar.html            # Edición de producto
│       ├── eliminar.html          # Confirmación de borrado
│       ├── login.html             # Inicio de sesión
│       └── registro.html          # Registro de usuarios
│
├── manage.py                      # Utilidad de administración de Django
├── requirements.txt               # Dependencias del proyecto
├── .env.example                   # Plantilla de variables de entorno
├── .gitignore                     # Archivos excluidos de Git
└── README.md                      # Este documento
```

---

## Comandos útiles

```bash
# Servidor de desarrollo
python manage.py runserver

# Crear migraciones tras cambiar modelos
python manage.py makemigrations
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Abrir consola interactiva de Django
python manage.py shell

# Ejecutar pruebas
python manage.py test

# Revisar configuración para producción
python manage.py check --deploy
```

---

## Ramas del repositorio

| Rama | Propósito |
|---|---|
| `main` | Versión estable / publicada. |
| `desarrollo` | Rama de trabajo para nuevos cambios. |

Ambas ramas se mantienen sincronizadas con el mismo contenido.

Flujo sugerido:

```bash
git checkout desarrollo
# ... realizar cambios ...
git add .
git commit -m "Descripción del cambio"
git push origin desarrollo

# Publicar en main
git checkout main
git merge --ff-only origin/desarrollo
git push origin main
git checkout desarrollo
```

---

## Solución de problemas

| Problema | Causa probable | Solución |
|---|---|---|
| `ImproperlyConfigured: Falta DJANGO_SECRET_KEY` | No existe `.env` o está incompleto. | Copia `.env.example` a `.env` y define la clave. |
| `Can't connect to MySQL server` / timeout | Host, puerto, usuario o contraseña incorrectos; el clúster está pausado. | Revisa las variables `TIDB_*` y el estado del clúster en TiDB Cloud. |
| Error de certificado SSL | Bundle de certificados desactualizado. | Ejecuta `pip install --upgrade certifi`. |
| `403 Forbidden` al crear/editar/eliminar | El usuario no es superusuario. | Otorga `is_superuser` desde el admin o crea un superusuario. |
| Redirección constante a `/login/` | Sesión no iniciada o expirada. | Inicia sesión nuevamente. |

---

## Seguridad

- `SECRET_KEY` y credenciales de base de datos viven únicamente en `.env`.
- `.env`, `db.sqlite3`, `venv/`, `__pycache__/` y archivos de editor están excluidos vía `.gitignore`.
- Todas las vistas que modifican datos usan `@login_required` y `@user_passes_test`.
- Los formularios incluyen `{% csrf_token %}` para protección contra CSRF.
- Las conexiones a TiDB Cloud usan SSL con validación de hostname.

> Para producción se recomienda: `DEBUG = False`, definir `ALLOWED_HOSTS`, servir archivos estáticos, usar HTTPS y una `SECRET_KEY` propia del entorno.
