from django.urls import path
from . import views

app_name = 'nucleo'

urlpatterns = [
    path('bitacora/', views.bitacora, name='bitacora'),
    path('acceso-denegado/', views.denegado, name='denegado'),
]
