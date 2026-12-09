from django.shortcuts import render
from nucleo import datos as D


def login(request):
    """GDU-001"""
    return render(request, 'usuarios/login.html', {'activo': 'usuarios:login', 'D': D})


def recuperar(request):
    """GDU-002"""
    return render(request, 'usuarios/recuperar.html', {'activo': 'usuarios:recuperar', 'D': D})


def salir(request):
    """GDU-005"""
    return render(request, 'usuarios/salir.html', {'activo': 'usuarios:salir', 'D': D})


def lista(request):
    """GDU-004"""
    return render(request, 'usuarios/lista.html', {'activo': 'usuarios:lista', 'D': D})


def nuevo(request):
    """GDU-003"""
    return render(request, 'usuarios/nuevo.html', {'activo': 'usuarios:lista', 'D': D})

