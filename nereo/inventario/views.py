from django.shortcuts import render
from nucleo import datos as D


def existencias(request):
    """INV-003 NOT-002"""
    return render(request, 'inventario/existencias.html', {'activo': 'inventario:existencias', 'D': D})


def entrada(request):
    """INV-001"""
    return render(request, 'inventario/entrada.html', {'activo': 'inventario:existencias', 'D': D})


def salida(request):
    """INV-002"""
    return render(request, 'inventario/salida.html', {'activo': 'inventario:existencias', 'D': D})


def reservas(request):
    """INV-004"""
    return render(request, 'inventario/reservas.html', {'activo': 'inventario:reservas', 'D': D})


def traslado(request):
    """INV-005"""
    return render(request, 'inventario/traslado.html', {'activo': 'inventario:traslado', 'D': D})

