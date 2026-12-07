import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend1_login.settings')
django.setup()

from django.contrib.auth.models import User

# Crear usuario con contraseña conocida
user = User.objects.create_user(
    username='cesar',
    email='cesar@correo.com',
    password='cesar123'
)
print(f'Usuario creado: {user.username}')
print(f'Credenciales: cesar / cesar123')
