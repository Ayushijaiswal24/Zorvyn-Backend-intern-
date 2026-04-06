import os
import sys

sys.path.append(r'e:\Zorvyn')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_backend.settings')

import django
from django.contrib.auth.hashers import make_password

django.setup()

from users.models import User

email = 'ayushijai2004@gmail.com'
pwd = 'Ayushiji'

user, created = User.objects.get_or_create(
    email=email,
    defaults={
        'name': 'Ayushi Jai',
        'role': User.Role.ADMIN,
        'password': make_password(pwd),
        'is_active': True,
    }
)

if not created:
    user.name = 'Ayushi Jai'
    user.role = User.Role.ADMIN
    user.password = make_password(pwd)
    user.is_active = True
    user.save()

print('created' if created else 'updated', user.email, user.role, user.is_active)
