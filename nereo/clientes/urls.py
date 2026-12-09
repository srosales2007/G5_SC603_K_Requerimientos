from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [
    path('clientes/', views.lista, name='lista'),
    path('clientes/nuevo/', views.nuevo, name='nuevo'),
    path('clientes/1/', views.ficha, name='ficha'),
    path('web/consultar-cotizacion/', views.consulta, name='consulta'),
]
