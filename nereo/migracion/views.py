from django.shortcuts import render
from nucleo import datos as D


def carga(request):
    """MIG-001 MIG-002"""
    return render(request, 'migracion/carga.html', {'activo': 'migracion:carga', 'D': D})

