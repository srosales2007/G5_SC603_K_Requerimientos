from django.shortcuts import render
from nucleo import datos as D


def lista(request):
    """CAT-003"""
    return render(request, 'catalogo/lista.html', {'activo': 'catalogo:lista', 'D': D})


def nuevo(request):
    """CAT-001"""
    return render(request, 'catalogo/nuevo.html', {'activo': 'catalogo:lista', 'D': D})


def editar(request):
    """CAT-002"""
    return render(request, 'catalogo/editar.html', {'activo': 'catalogo:lista', 'D': D})

