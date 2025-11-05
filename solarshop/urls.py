from django.contrib import admin
from django.urls import path, include
from core.views import index, register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('core/', include('core.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', register, name='register'),
]
