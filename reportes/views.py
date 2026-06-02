from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .services import consultar_ventas, consultar_pagos, consultar_anulaciones, consultar_auditoria, \
    consultar_establecimientos, consultar_tdv
from django.conf import settings

@login_required
def home(request):
    return render(request, 'home.html')

@login_required
def ventas(request):
    operador = request.GET.get("operador")
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")

    registros = []

    if operador:
        database_name = settings.SQLSERVER_CONFIG["DATABASES"][operador]

        registros = consultar_ventas(
            database_name=database_name,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )

    return render(request, "ventas.html", {
        "registros": registros,
        "operador": operador,
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
    })

@login_required
def pagos(request):
    operador = request.GET.get("operador")
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")

    registros = []

    if operador:
        database_name = settings.SQLSERVER_CONFIG["DATABASES"][operador]

        registros = consultar_pagos(
            database_name=database_name,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )

    return render(request, "pagos.html", {
        "registros": registros,
        "operador": operador,
        "fecha_inicio": fecha_inicio,
        "fecha_fin": fecha_fin,
    })

@login_required
def anulaciones(request):
    operador = request.GET.get("operador")
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")

    registros = []

    if operador:
        database_name = settings.SQLSERVER_CONFIG["DATABASES"][operador]

        registros = consultar_anulaciones(
            database_name=database_name,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )

    return render(
        request,
        "anulaciones.html",
        {
            "registros": registros,
            "operador": operador,
            "fecha_inicio": fecha_inicio,
            "fecha_fin": fecha_fin,
        }
    )

@login_required
def auditoria(request):

    operador = request.GET.get("operador")
    fecha_inicio = request.GET.get("fecha_inicio")
    fecha_fin = request.GET.get("fecha_fin")

    registros = []

    if operador:
        registros = consultar_auditoria(
            settings.SQLSERVER_CONFIG["DATABASES"][operador],
            fecha_inicio,
            fecha_fin
        )

    return render(
        request,
        "auditorias.html",
        {
            "registros": registros,
            "operador": operador,
            "fecha_inicio": fecha_inicio,
            "fecha_fin": fecha_fin,
        }
    )

@login_required
def establecimientos(request):

    operador = request.GET.get("operador")

    registros = []

    if operador:
        registros = consultar_establecimientos(
            settings.SQLSERVER_CONFIG["DATABASES"][operador]
        )

    return render(
        request,
        "establecimientos.html",
        {
            "registros": registros,
            "operador": operador,
        }
    )

@login_required
def tdv(request):

    operador = request.GET.get("operador")

    registros = []

    if operador:
        database_name = settings.SQLSERVER_CONFIG["DATABASES"][operador]

        registros = consultar_tdv(database_name)

    return render(
        request,
        "tdv.html",
        {
            "registros": registros,
            "operador": operador,
        },
    )

