# BackEndApiUsuario

API REST de autenticación de usuarios desarrollada con **Django**, **Django REST Framework** y **SimpleJWT**, pensada para integrarse con el cliente frontend (`FrontEnd1_Login`).

---

## Tecnologías

- Python 3.11+
- Django 6.1.3
- Django REST Framework 3.18.3
- djangorestframework-simplejwt 5.5.1
- django-cors-headers 4.9.0
- SQLite (`db.sqlite3`)
- Docker / Docker Compose (opcional)

---

## Estructura del proyecto

```text
BackEndApiUsuario/
├── backend1_login/      # Configuración principal de Django (settings, urls, wsgi/asgi)
├── LoginUser/           # App con serializers, vistas y rutas de registro/perfil
├── create_user_temp.py  # Script auxiliar para crear un usuario de prueba
├── db.sqlite3           # Base de datos SQLite local
├── Dockerfile           # Imagen Docker basada en Python 3.11-slim
├── docker-compose.yml   # Servicio backend en el puerto 8000
├── manage.py            # CLI administrativa de Django
└── requirements.txt     # Dependencias de Python
```

---

## Endpoints disponibles

| Método | Ruta | Autenticación | Descripción |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/registro/` | Pública | Registra un usuario (`username`, `email`, `password`, `first_name`, `last_name`). |
| `POST` | `/api/token/` | Pública | Inicia sesión y devuelve los tokens JWT (`access` y `refresh`). |
| `POST` | `/api/token/refresh/` | Pública | Genera un nuevo `access` token a partir del `refresh` token. |
| `GET` | `/api/perfil/` | `Bearer <token>` | Devuelve `id`, `username`, `email` y `nombre_completo` del usuario autenticado. |
| `GET` | `/admin/` | Sesión Django | Panel de administración de Django. |

---

## Cómo ejecutarlo en local

### Opción 1: Ejecución directa con Python

1. Clona el repositorio y entra a la carpeta del proyecto:
   ```bash
   git clone https://github.com/CesarP-Prado/BackEndApiUsuario.git
   cd BackEndApiUsuario
   ```

2. *(Opcional recomendado)* Crea y activa un entorno virtual:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

4. Aplica las migraciones de la base de datos:
   ```bash
   python manage.py migrate
   ```

5. *(Opcional)* Crea un usuario de prueba si aún no tienes uno:
   ```bash
   python create_user_temp.py
   ```
   *(Esto crea el usuario `cesar` con contraseña `cesar123`; si ya existe en `db.sqlite3`, puedes crear otro desde `/api/registro/` o `python manage.py createsuperuser`.)*

6. Levanta el servidor de desarrollo:
   ```bash
   python manage.py runserver
   ```

El backend quedará disponible en `http://127.0.0.1:8000/`.

### Opción 2: Con Docker Compose

```bash
docker compose up --build
```

El servicio quedará expuesto en `http://localhost:8000/`.
