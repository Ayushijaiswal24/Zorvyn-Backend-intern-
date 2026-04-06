import subprocess
import sys
import os

# Change to the project directory
os.chdir(r'e:\Zorvyn')

# Install requirements
try:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
    print("Requirements installed successfully")
except subprocess.CalledProcessError as e:
    print(f"Failed to install requirements: {e}")

# Run Django migrations
try:
    subprocess.run([sys.executable, 'manage.py', 'migrate'], check=True)
    print("Migrations applied successfully")
except subprocess.CalledProcessError as e:
    print(f"Failed to apply migrations: {e}")

# Run Django check
try:
    subprocess.run([sys.executable, 'manage.py', 'check'], check=True)
    print("Django check passed")
except subprocess.CalledProcessError as e:
    print(f"Django check failed: {e}")

print("Setup complete")