from django.urls import path
from . import views

app_name = 'inventario'

urlpatterns = [
    path('inventario/', views.existencias, name='existencias'),
    path('inventario/entrada/', views.entrada, name='entrada'),
    path('inventario/salida/', views.salida, name='salida'),
    path('inventario/reservas/', views.reservas, name='reservas'),
    path('inventario/traslado/', views.traslado, name='traslado'),
]
