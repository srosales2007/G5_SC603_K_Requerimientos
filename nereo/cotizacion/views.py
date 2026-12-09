from django.shortcuts import render
from nucleo import datos as D


def lista(request):
    """COT"""
    return render(request, 'cotizacion/lista.html', {'activo': 'cotizacion:lista', 'D': D})


def estimacion(request):
    """COT-001 COT-006"""
    return render(request, 'cotizacion/estimacion.html', {'activo': 'solicitudes:lista', 'D': D})


def alternativas(request):
    """COT-002"""
    return render(request, 'cotizacion/alternativas.html', {'activo': 'solicitudes:lista', 'D': D})


def editar(request):
    """COT-003"""
    return render(request, 'cotizacion/editar.html', {'activo': 'cotizacion:lista', 'D': D})


def pdf(request):
    """COT-003"""
    return render(request, 'cotizacion/pdf.html', {'activo': 'cotizacion:lista', 'D': D})


def aprobar(request):
    """COT-004"""
    return render(request, 'cotizacion/aprobar.html', {'activo': 'cotizacion:lista', 'D': D})


def modelo(request):
    """COT-005 COT-006"""
    return render(request, 'cotizacion/modelo.html', {'activo': 'cotizacion:modelo', 'D': D})

