from django.shortcuts import render
from nucleo import datos as D


def bitacora(request):
    """RNF-001 · Bitácora de auditoría"""
    return render(request, 'nucleo/bitacora.html', {'activo': 'nucleo:bitacora', 'D': D})


def denegado(request):
    """RNF-001 · Acceso denegado"""
    return render(request, 'nucleo/denegado.html', {'activo': 'nucleo:denegado', 'D': D})

