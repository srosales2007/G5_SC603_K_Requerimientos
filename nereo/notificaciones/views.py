from django.shortcuts import render
from nucleo import datos as D


def lista(request):
    """NOT-001"""
    return render(request, 'notificaciones/lista.html', {'activo': 'notificaciones:lista', 'D': D})

