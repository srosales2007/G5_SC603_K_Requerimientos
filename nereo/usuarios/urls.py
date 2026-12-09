from django.urls import path
from . import views

app_name = 'usuarios'

urlpatterns = [
    path('', views.login, name='login'),
    path('recuperar/', views.recuperar, name='recuperar'),
    path('salir/', views.salir, name='salir'),
    path('usuarios/', views.lista, name='lista'),
    path('usuarios/nuevo/', views.nuevo, name='nuevo'),
]
