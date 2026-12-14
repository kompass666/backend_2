import os

from django.core.management.base import BaseCommand

from users.models import User


class Command(BaseCommand):
    help = "Создаёт администратора из переменных окружения"

    def handle(self, *args, **options):
        username = os.environ.get("ADMIN_USERNAME", "admin")
        password = os.environ.get("ADMIN_PASSWORD", "admin12345")
        if User.objects.filter(username=username).exists():
            self.stdout.write(f"Администратор {username} уже существует")
            return
        User.objects.create_superuser(username=username, password=password)
        self.stdout.write(f"Администратор {username} создан")
