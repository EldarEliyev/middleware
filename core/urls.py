from django.contrib import admin
from django.urls import path
from logger_app.views import hello_world

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/hello/', hello_world),
]