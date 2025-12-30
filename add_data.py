import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "django_rest_main.settings")
import django
django.setup()
from blogs.models import Blog

Blog.objects.create(blog_tittle='Blog Post 1', blog_body='This is the first blog post.')
Blog.objects.create(blog_tittle='Blog Post 2', blog_body='This is the second blog post.')
Blog.objects.create(blog_tittle='Blog Post 3', blog_body='This is the third blog post.')