import os
import django
from django.core.management import call_command

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
django.setup()

print("Running makemigrations...")
try:
    call_command("makemigrations", "users")
    print("makemigrations done.")
except Exception as e:
    print(f"Error makemigrations: {e}")

print("Running migrate...")
try:
    call_command("migrate")
    print("migrate done.")
except Exception as e:
    print(f"Error migrate: {e}")
