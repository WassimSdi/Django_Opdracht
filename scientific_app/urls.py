from django.urls import path
from . import views

urlpatterns = [
    path('', views.bereken_view, name='bereken_pagina'),
]