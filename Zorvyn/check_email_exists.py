import os
import sys
sys.path.append(r'e:\Zorvyn')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_backend.settings')
import django
django.setup()
from users.models import User
email = 'nik@gmail.com'
print('exact exists:', User.objects.filter(email__iexact=email).count())
print('similar records:')
for u in User.objects.filter(email__icontains='nik'):
    print(u.email, u.role, u.is_active)
