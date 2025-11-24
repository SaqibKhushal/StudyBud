from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home page + Room URLs now handled by base app
    path('', include('base.urls')),
]
