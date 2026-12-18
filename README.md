# InventarioDB

Aplicación web con Django para gestionar inventario (productos y proveedores). Incluye inicio de sesión separado para usuario normal y administrador, panel web y una API JSON.

## Qué hace
- Lista productos con su valor y stock.
- Permite a usuarios normales ver el inventario y consultar la API (solo lectura).
- Permite al administrador (con sesión iniciada) crear, editar y eliminar productos y proveedores.
- Expone los datos por API REST (`/api/`).

## Cómo ejecutarla

```bash
# 1. Crear y activar entorno virtual
python -m venv venv

# Windows (PowerShell)
venv\Scripts\activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar variables de entorno
# Copia .env.example a .env y completa tus credenciales
copy .env.example .env

# 4. Aplicar migraciones y ejecutar
python manage.py migrate
python manage.py runserver
```

App: http://127.0.0.1:8000/

## Usuario de prueba

> Ajusta estas credenciales si tu proyecto usa otras. Si no tienes usuario, crea uno:

```bash
python manage.py createsuperuser
```

| Rol | Usuario | Contraseña | Acceso |
|---|---|---|---|
| Administrador | `admin` | *(la que definas al crear el superusuario)* | Login admin + CRUD + API (lectura/escritura) |
| Usuario normal | `usuario` | *(crear desde `/registro/`)* | Login usuario + ver inventario + API (solo lectura) |

- Login usuario: `http://127.0.0.1:8000/login/`
- Login administrador: `http://127.0.0.1:8000/login/admin/`

## API (requiere sesión iniciada)

| Método | Dirección | Descripción | Permiso |
|---|---|---|---|
| GET | `/api/` | Raíz de la API | Usuario autenticado |
| GET | `/api/datos/` | Listar productos | Usuario autenticado |
| POST | `/api/datos/` | Crear producto | Solo administrador |
| GET | `/api/datos/<id>/` | Ver un producto | Usuario autenticado |
| PUT/PATCH | `/api/datos/<id>/` | Editar producto | Solo administrador |
| DELETE | `/api/datos/<id>/` | Eliminar producto | Solo administrador |
| GET | `/api/proveedores/` | Listar proveedores | Usuario autenticado |
| POST | `/api/proveedores/` | Crear proveedor | Solo administrador |
| GET | `/api/proveedores/<id>/` | Ver un proveedor | Usuario autenticado |
| PUT/PATCH | `/api/proveedores/<id>/` | Editar proveedor | Solo administrador |
| DELETE | `/api/proveedores/<id>/` | Eliminar proveedor | Solo administrador |
