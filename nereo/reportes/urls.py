from django.urls import path
from . import views

app_name = 'reportes'

urlpatterns = [
    path('panel/', views.panel, name='panel'),
    path('reportes/', views.reportes, name='reportes'),
]
