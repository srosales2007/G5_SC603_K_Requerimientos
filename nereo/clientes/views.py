from django.shortcuts import render
from nucleo import datos as D


def lista(request):
    """CLI-002"""
    return render(request, 'clientes/lista.html', {'activo': 'clientes:lista', 'D': D})


def nuevo(request):
    """CLI-001"""
    return render(request, 'clientes/nuevo.html', {'activo': 'clientes:lista', 'D': D})


def ficha(request):
    """CLI-002"""
    return render(request, 'clientes/ficha.html', {'activo': 'clientes:lista', 'D': D})


def consulta(request):
    """CLI-003"""
    return render(request, 'clientes/consulta.html', {'activo': 'clientes:consulta', 'D': D})

