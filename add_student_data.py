import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_rest_main.settings")
import django
django.setup()
from students.models import Student

Student.objects.create(name='John Doe', age=20, email='john.doe@example.com')
Student.objects.create(name='Jane Smith', age=22, email='jane.smith@example.com')
Student.objects.create(name='Peter Jones', age=21, email='peter.jones@example.com')