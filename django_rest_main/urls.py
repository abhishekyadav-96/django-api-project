from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', RedirectView.as_view(url='students/')),
    path('admin/', admin.site.urls),
    #web application endpoints
    path('students/', include('students.urls')),
    

    #api endpoints can be added here
    path('api/v1/', include('api.urls')),
]