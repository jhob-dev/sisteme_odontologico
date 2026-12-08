import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        'Crea un superusuario a partir de las variables de entorno '
        'DJANGO_SUPERUSER_USERNAME, DJANGO_SUPERUSER_PASSWORD y '
        'DJANGO_SUPERUSER_EMAIL. No hace nada si ya existe o si las '
        'variables no estan definidas.'
    )

    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', '').strip()
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', '')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '').strip()

        if not username or not password:
            return

        User = get_user_model()
        if User.objects.filter(username=username).exists():
            self.stdout.write(f'Usuario "{username}" ya existe, se omite.')
            return

        User.objects.create_superuser(
            username=username, email=email, password=password
        )
        self.stdout.write(f'Superusuario "{username}" creado.')
