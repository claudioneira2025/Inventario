# Inventario

Aplicación web de inventario desarrollada con Django. Permite listar, crear, editar y eliminar productos (nombre, valor y stock).

## Requisitos

- Python 3.12 o superior
- Django 5.2

## Configuración de la base de datos

El proyecto usa TiDB Cloud. Las credenciales se leen desde un archivo `.env`
que **no se sube a GitHub**:

```bash
copy .env.example .env
```

Luego edita `.env` con tu `DJANGO_SECRET_KEY` y las credenciales de TiDB.

## Instalación

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

La aplicación queda disponible en <http://127.0.0.1:8000/>.

## Estructura

```
config/         Configuración del proyecto Django
InventarioDB/   Aplicación de inventario (modelos, vistas, plantillas)
manage.py       Utilidad de administración de Django
```

## Ramas

- `main`: versión estable.
- `desarrollo`: rama de trabajo para nuevos cambios.
