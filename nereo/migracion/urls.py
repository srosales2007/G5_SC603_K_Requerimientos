from django.urls import path
from . import views

app_name = 'migracion'

urlpatterns = [
    path('migracion/', views.carga, name='carga'),
]
