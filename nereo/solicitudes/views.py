from django.shortcuts import render
from nucleo import datos as D


def lista(request):
    """SOL-003"""
    return render(request, 'solicitudes/lista.html', {'activo': 'solicitudes:lista', 'D': D})


def nueva(request):
    """SOL-002"""
    return render(request, 'solicitudes/nueva.html', {'activo': 'solicitudes:lista', 'D': D})


def web(request):
    """SOL-001"""
    return render(request, 'solicitudes/web.html', {'activo': 'solicitudes:web', 'D': D})

