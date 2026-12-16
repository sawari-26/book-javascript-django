from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # HTML Templates
    path('books/', include('books.urls')),

    # REST API
    path('api/', include('books.api_urls')),
]