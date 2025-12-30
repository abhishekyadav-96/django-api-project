from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student-list'),
    path('api/', views.StudentListCreate.as_view(), name='student-list-create'),
]