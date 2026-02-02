import os
import subprocess
import sys

def run(cmd):
    print(f"Running: {cmd}")
    ret = subprocess.call(cmd, shell=True)
    if ret != 0:
        print(f"Command failed: {cmd}")
        return False
    return True

log_file = "setup.log"
sys.stdout = open(log_file, "w")
sys.stderr = sys.stdout

print("Starting setup...")

# Check Django
try:
    import django
    print(f"Django imported: {django.get_version()}")
except ImportError:
    print("Django not found. Installing...")
    if not run(f"{sys.executable} -m pip install django"):
        print("Failed to install Django.")
        sys.exit(1)

# Start Project
if not os.path.exists("manage.py"):
    print("Creating project...")
    if not run(f"{sys.executable} -m django startproject myproject ."):
        print("Failed to start project.")
else:
    print("Project already exists.")

# Start App
if not os.path.exists("users"):
    print("Creating app 'users'...")
    if not run(f"{sys.executable} manage.py startapp users"):
        print("Failed to start app.")
else:
    print("App 'users' already exists.")

print("Setup complete.")
