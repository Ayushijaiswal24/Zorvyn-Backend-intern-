import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_backend.settings')
import django
django.setup()
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.conf import settings
serializer = TokenObtainPairSerializer()
print(list(serializer.fields))
print('AUTH_USER_MODEL', settings.AUTH_USER_MODEL)
