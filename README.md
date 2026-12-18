RutaSur Fleet & Service API

Django + Django REST Framework + MySQL + JWT.

Instalación

1. `python -m venv venv` y activarlo
2. `pip install -r requirements.txt`
3. Copiar `.env.example` como `.env` y configurar tus variables (`SECRET_KEY`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`)
4. Crear la base de datos directamente en MySQL Workbench
5. `python manage.py migrate`
6. `python manage.py cargar_datos` (datos de prueba y usuarios `admin` y `tecnico`) y/o `python manage.py createsuperuser` si deseas crear un superusuario
7. `python manage.py runserver`

Uso

1. `POST /api/token/` con `{"username": "<usuario>", "password": "<clave>"}`
2. Enviar `Authorization: Bearer <access>` en cada petición a `/api/clientes/`, `/api/categorias/`, `/api/vehiculos/` y `/api/ordenes/`.
