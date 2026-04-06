import os
import requests
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_backend.settings')
import django
django.setup()
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
User = get_user_model()
user = User.objects.filter(email='ayushijai2004@gmail.com').first()
if not user:
    raise SystemExit('Admin user not found')
refresh = RefreshToken.for_user(user)
access = str(refresh.access_token)
for path in ['/api/users/', '/api/transactions/']:
    r = requests.get(f'http://127.0.0.1:8000{path}', headers={'Authorization': f'Bearer {access}'})
    print(path, r.status_code)
    print(r.text)
