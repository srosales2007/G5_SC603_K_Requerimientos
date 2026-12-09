from django.urls import path
from . import views

app_name = 'solicitudes'

urlpatterns = [
    path('solicitudes/', views.lista, name='lista'),
    path('solicitudes/nueva/', views.nueva, name='nueva'),
    path('web/solicitar-cotizacion/', views.web, name='web'),
]
