from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('scientific/', include('scientific_app.urls')), # We geven je app nu een eigen prefix
]