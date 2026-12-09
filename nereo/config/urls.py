from django.urls import include, path

urlpatterns = [
    path('', include('usuarios.urls')),
    path('', include('nucleo.urls')),
    path('', include('reportes.urls')),
    path('', include('notificaciones.urls')),
    path('', include('solicitudes.urls')),
    path('', include('cotizacion.urls')),
    path('', include('clientes.urls')),
    path('', include('catalogo.urls')),
    path('', include('inventario.urls')),
    path('', include('migracion.urls')),
]
