from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from blogs.views import BlogViewSet, CommentViewSet

router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')
router.register('blogs', BlogViewSet, basename='blog')
router.register('comments', CommentViewSet, basename='comment')

urlpatterns = [
    path('students/', views.students_view),
    path('students/<int:pk>/', views.student_detail_view),
    path('', include(router.urls)),
]