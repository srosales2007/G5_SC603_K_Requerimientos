"""Datos comunes a todas las pantallas internas (menú por rol, usuario, notificaciones)."""

MENU = [
    ('Principal', [
        ('reportes:panel', 'bi-house-door', 'Panel', 'ADMINISTRADOR'),
        ('notificaciones:lista', 'bi-bell', 'Notificaciones', 'TODOS'),
    ]),
    ('Ventas', [
        ('solicitudes:lista', 'bi-inbox', 'Solicitudes', 'ADMINISTRADOR ASESOR'),
        ('cotizacion:lista', 'bi-calculator', 'Cotizaciones', 'ADMINISTRADOR ASESOR'),
        ('clientes:lista', 'bi-person-vcard', 'Clientes', 'ADMINISTRADOR ASESOR'),
    ]),
    ('Operación', [
        ('catalogo:lista', 'bi-box-seam', 'Catálogo', 'TODOS'),
        ('inventario:existencias', 'bi-boxes', 'Inventario', 'TODOS'),
        ('inventario:reservas', 'bi-bookmark-check', 'Reservas', 'ADMINISTRADOR ASESOR'),
        ('inventario:traslado', 'bi-arrow-left-right', 'Traslados', 'ADMINISTRADOR BODEGUERO'),
    ]),
    ('Gestión', [
        ('reportes:reportes', 'bi-bar-chart-line', 'Reportes', 'TODOS'),
        ('cotizacion:modelo', 'bi-cpu', 'Modelo Nereo', 'ADMINISTRADOR'),
        ('migracion:carga', 'bi-cloud-upload', 'Migración de datos', 'ADMINISTRADOR'),
        ('usuarios:lista', 'bi-people', 'Usuarios', 'ADMINISTRADOR'),
        ('nucleo:bitacora', 'bi-shield-lock', 'Bitácora', 'ADMINISTRADOR'),
    ]),
]


def nereo(request):
    rol = request.GET.get('rol', 'ADMINISTRADOR')
    menu = []
    for sec, items in MENU:
        vis = [i for i in items if i[3] == 'TODOS' or rol in i[3].split()]
        if vis:
            menu.append((sec, vis))
    nombres = {'ADMINISTRADOR': 'Santiago Rosales', 'ASESOR': 'Laura Jiménez', 'BODEGUERO': 'Carlos Mora'}
    return {
        'menu': menu,
        'usuario': {'nombre': nombres.get(rol, 'Santiago Rosales'), 'rol': rol},
        'no_leidas': 4,
        'tipo_cambio': '508,35',
    }
