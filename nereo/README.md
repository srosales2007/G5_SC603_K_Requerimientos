# Nereo – Capa de presentación (DN02)

Sistema Inteligente de Estimación, Cotización e Inventario para CR Piscinas · Grupo 5 · SC-603.

Tecnologías (Escenario 1 del IN02 y DN01): Python 3.12, Django 5.1 (plantillas), Bootstrap 5.3,
Bootstrap Icons 1.11, Chart.js 4, tipografías Poppins e Inter.

## Ejecutar

```
pip install -r requirements.txt
python manage.py runserver
```

Abrir http://127.0.0.1:8000/ (inicio de sesión). Agregar `?rol=ASESOR` o `?rol=BODEGUERO` a cualquier
pantalla para ver el menú de ese rol.

## Estructura

Una aplicación de Django por módulo (DN01, Tabla 3): `usuarios`, `clientes`, `catalogo`, `solicitudes`,
`cotizacion`, `inventario`, `migracion`, `notificaciones`, `reportes` y `nucleo`.
Las plantillas están en `templates/<módulo>/` y los datos de diseño en `static/css/nereo.css`.
Los datos de las pantallas son de ejemplo (`nucleo/datos.py`); en la siguiente etapa se reemplazan por los
modelos conectados a PostgreSQL.
