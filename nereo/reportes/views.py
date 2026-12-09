from django.shortcuts import render
from nucleo import datos as D


def panel(request):
    """REP-003"""
    return render(request, 'reportes/panel.html', {'activo': 'reportes:panel', 'D': D})


def reportes(request):
    """REP-001 REP-002"""
    return render(request, 'reportes/reportes.html', {'activo': 'reportes:reportes', 'D': D})

