"""Datos de ejemplo para el prototipo de la capa de presentación.
En la versión final estos datos vienen de PostgreSQL a través de los modelos de cada aplicación."""

BODEGAS = ['MONTENEGRO', 'EL REY', 'SANTA ANA']
CATEGORIAS = ['BOMBAS', 'FILTROS', 'VALVULAS', 'TUBERIA', 'REVESTIMIENTOS', 'CENEFAS', 'ILUMINACION', 'CALEFACCION', 'QUIMICOS', 'ACCESORIOS']
PROVINCIAS = ['San José', 'Alajuela', 'Cartago', 'Heredia', 'Guanacaste', 'Puntarenas', 'Limón']

USUARIOS = [
    dict(id=1, nombre='Santiago Rosales Arceyut', usuario='srosales', correo='srosales@crpiscinas.com', rol='ADMINISTRADOR', bodega='—', activo=True, ultimo='09/12/2026 14:02'),
    dict(id=2, nombre='Laura Jiménez Vargas', usuario='ljimenez', correo='ljimenez@crpiscinas.com', rol='ASESOR', bodega='—', activo=True, ultimo='09/12/2026 13:48'),
    dict(id=3, nombre='Andrés Solano Quesada', usuario='asolano', correo='asolano@crpiscinas.com', rol='ASESOR', bodega='—', activo=True, ultimo='09/12/2026 11:15'),
    dict(id=4, nombre='María Fernanda Rojas', usuario='mrojas', correo='mrojas@crpiscinas.com', rol='ASESOR', bodega='—', activo=True, ultimo='08/12/2026 17:30'),
    dict(id=5, nombre='Carlos Mora Céspedes', usuario='cmora', correo='cmora@crpiscinas.com', rol='BODEGUERO', bodega='MONTENEGRO', activo=True, ultimo='09/12/2026 08:05'),
    dict(id=6, nombre='Diego Ramírez Brenes', usuario='dramirez', correo='dramirez@crpiscinas.com', rol='BODEGUERO', bodega='EL REY', activo=True, ultimo='09/12/2026 07:58'),
    dict(id=7, nombre='Kevin Alfaro Chaves', usuario='kalfaro', correo='kalfaro@crpiscinas.com', rol='BODEGUERO', bodega='SANTA ANA', activo=False, ultimo='12/11/2026 16:20'),
]

CLIENTES = [
    dict(id=1, nombre='Condominio Vista Real', tipo='EMPRESA', ident='3101654321', tel='2290-1122', correo='admin@vistareal.cr', prov='Heredia', canton='Santo Domingo', cot=3),
    dict(id=2, nombre='Mariana Chaves Soto', tipo='PERSONA', ident='112340567', tel='8812-3344', correo='mchaves@gmail.com', prov='San José', canton='Escazú', cot=1),
    dict(id=3, nombre='Hotel Playa Hermosa', tipo='EMPRESA', ident='3101789012', tel='2672-0011', correo='mantenimiento@playahermosa.cr', prov='Guanacaste', canton='Carrillo', cot=2),
    dict(id=4, nombre='José Pablo Arias Mena', tipo='PERSONA', ident='206780123', tel='8701-5566', correo='jparias@hotmail.com', prov='Alajuela', canton='Grecia', cot=1),
    dict(id=5, nombre='Club Deportivo La Sabana', tipo='EMPRESA', ident='3002123456', tel='2231-7788', correo='piscina@cdsabana.cr', prov='San José', canton='San José', cot=0),
]

PRODUCTOS = [
    dict(codigo='BOM-150', nombre='Bomba Hayward Super Pump 1.5 HP', cat='BOMBAS', marca='Hayward', unidad='UNIDAD', costo=310.00, precio=445.00, exist=14, res=3, minimo=5),
    dict(codigo='FIL-24A', nombre='Filtro de arena Pentair Triton 24"', cat='FILTROS', marca='Pentair', unidad='UNIDAD', costo=520.00, precio=735.00, exist=6, res=2, minimo=4),
    dict(codigo='VAL-MP2', nombre='Válvula multipuerto 2" Hayward', cat='VALVULAS', marca='Hayward', unidad='UNIDAD', costo=95.00, precio=139.00, exist=22, res=4, minimo=8),
    dict(codigo='TUB-PVC2', nombre='Tubo PVC SCH40 2" (6 m)', cat='TUBERIA', marca='Durman', unidad='UNIDAD', costo=18.50, precio=27.90, exist=180, res=40, minimo=60),
    dict(codigo='REV-AZ20', nombre='Azulejo vítreo azul 2x2 cm', cat='REVESTIMIENTOS', marca='Ezarri', unidad='METRO2', costo=24.00, precio=38.50, exist=95, res=72, minimo=40),
    dict(codigo='CEN-BLA', nombre='Cenefa decorativa blanca 30 cm', cat='CENEFAS', marca='Porcelanite', unidad='METRO', costo=9.80, precio=15.90, exist=8, res=6, minimo=20),
    dict(codigo='ILU-LED', nombre='Luz LED RGB sumergible 35 W', cat='ILUMINACION', marca='Pentair', unidad='UNIDAD', costo=145.00, precio=219.00, exist=0, res=0, minimo=6),
    dict(codigo='CAL-BC50', nombre='Bomba de calor 50 000 BTU', cat='CALEFACCION', marca='Hayward', unidad='UNIDAD', costo=1980.00, precio=2790.00, exist=3, res=1, minimo=2),
    dict(codigo='QUI-CL25', nombre='Cloro granulado 65 % (25 kg)', cat='QUIMICOS', marca='HTH', unidad='SACO', costo=88.00, precio=126.00, exist=31, res=6, minimo=12),
    dict(codigo='ACC-SKM', nombre='Desnatador (skimmer) boca ancha', cat='ACCESORIOS', marca='Hayward', unidad='UNIDAD', costo=62.00, precio=92.00, exist=17, res=2, minimo=6),
]
for p in PRODUCTOS:
    p['disp'] = p['exist'] - p['res']
    p['estado'] = 'SIN EXISTENCIA' if p['exist'] == 0 else ('BAJO MINIMO' if p['disp'] <= p['minimo'] else 'NORMAL')

SOLICITUDES = [
    dict(num='SOL-2026-00148', fecha='07/12/2026 09:12', cliente='Club Deportivo La Sabana', tipo='DEPORTIVA', pres='45 000,00', origen='WEB', estado='NUEVA', asesor='Sin asignar', horas=53),
    dict(num='SOL-2026-00151', fecha='08/12/2026 16:40', cliente='José Pablo Arias Mena', tipo='RESIDENCIAL', pres='12 500,00', origen='WHATSAPP', estado='NUEVA', asesor='Sin asignar', horas=22),
    dict(num='SOL-2026-00145', fecha='05/12/2026 10:05', cliente='Condominio Vista Real', tipo='CONDOMINIO', pres='28 000,00', origen='TELEFONO', estado='EN PROCESO', asesor='Laura Jiménez', horas=0),
    dict(num='SOL-2026-00142', fecha='03/12/2026 14:30', cliente='Hotel Playa Hermosa', tipo='HOTEL', pres='60 000,00', origen='WEB', estado='COTIZADA', asesor='Andrés Solano', horas=0),
    dict(num='SOL-2026-00139', fecha='01/12/2026 11:20', cliente='Mariana Chaves Soto', tipo='RESIDENCIAL', pres='15 000,00', origen='TIENDA', estado='COTIZADA', asesor='María F. Rojas', horas=0),
    dict(num='SOL-2026-00152', fecha='09/12/2026 08:02', cliente='(borrador sin cliente)', tipo='RESIDENCIAL', pres='—', origen='WHATSAPP', estado='BORRADOR', asesor='Laura Jiménez', horas=0),
]

COTIZACIONES = [
    dict(num='COT-2026-00087', fecha='09/12/2026', cliente='Condominio Vista Real', asesor='Laura Jiménez', alt='INTERMEDIA', total='26 418,35', estado='EMITIDA', vence='17/12/2026'),
    dict(num='COT-2026-00084', fecha='04/12/2026', cliente='Hotel Playa Hermosa', asesor='Andrés Solano', alt='SUPERIOR', total='58 902,10', estado='APROBADA', vence='12/12/2026'),
    dict(num='COT-2026-00081', fecha='02/12/2026', cliente='Mariana Chaves Soto', asesor='María F. Rojas', alt='BASICA', total='13 870,00', estado='EMITIDA', vence='10/12/2026'),
    dict(num='COT-2026-00075', fecha='20/11/2026', cliente='José Pablo Arias Mena', asesor='Laura Jiménez', alt='BASICA', total='11 240,60', estado='VENCIDA', vence='28/11/2026'),
    dict(num='COT-2026-00071', fecha='15/11/2026', cliente='Condominio Vista Real', asesor='Laura Jiménez', alt='INTERMEDIA', total='24 980,00', estado='RECHAZADA', vence='23/11/2026'),
]

ESTIMACION = [
    dict(prod='Bomba Hayward Super Pump 1.5 HP', cat='BOMBAS', cant='1,00', und='UNIDAD', pu='445,00', sub='445,00', disp=11, aj=False),
    dict(prod='Filtro de arena Pentair Triton 24"', cat='FILTROS', cant='1,00', und='UNIDAD', pu='735,00', sub='735,00', disp=4, aj=False),
    dict(prod='Válvula multipuerto 2" Hayward', cat='VALVULAS', cant='1,00', und='UNIDAD', pu='139,00', sub='139,00', disp=18, aj=False),
    dict(prod='Tubo PVC SCH40 2" (6 m)', cat='TUBERIA', cant='14,00', und='UNIDAD', pu='27,90', sub='390,60', disp=140, aj=False),
    dict(prod='Azulejo vítreo azul 2x2 cm', cat='REVESTIMIENTOS', cant='86,50', und='METRO2', pu='38,50', sub='3 330,25', disp=23, aj=False),
    dict(prod='Cenefa decorativa blanca 30 cm', cat='CENEFAS', cant='26,00', und='METRO', pu='15,90', sub='413,40', disp=2, aj=False),
    dict(prod='Luz LED RGB sumergible 35 W', cat='ILUMINACION', cant='2,00', und='UNIDAD', pu='219,00', sub='438,00', disp=0, aj=False),
    dict(prod='Cloro granulado 65 % (25 kg)', cat='QUIMICOS', cant='3,00', und='SACO', pu='126,00', sub='378,00', disp=25, aj=True),
    dict(prod='Desnatador (skimmer) boca ancha', cat='ACCESORIOS', cant='2,00', und='UNIDAD', pu='92,00', sub='184,00', disp=15, aj=False),
]
