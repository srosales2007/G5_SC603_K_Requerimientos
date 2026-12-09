from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('catalogo/', views.lista, name='lista'),
    path('catalogo/nuevo/', views.nuevo, name='nuevo'),
    path('catalogo/BOM-150/', views.editar, name='editar'),
]
