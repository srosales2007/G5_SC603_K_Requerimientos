from django.urls import path
from . import views

app_name = 'cotizacion'

urlpatterns = [
    path('cotizaciones/', views.lista, name='lista'),
    path('solicitudes/SOL-2026-00145/estimacion/', views.estimacion, name='estimacion'),
    path('solicitudes/SOL-2026-00145/alternativas/', views.alternativas, name='alternativas'),
    path('cotizaciones/COT-2026-00087/', views.editar, name='editar'),
    path('cotizaciones/COT-2026-00087/pdf/', views.pdf, name='pdf'),
    path('cotizaciones/COT-2026-00087/aprobar/', views.aprobar, name='aprobar'),
    path('modelo-nereo/', views.modelo, name='modelo'),
]
