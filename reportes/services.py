import pyodbc
from django.conf import settings


def get_connection(database_name):
    cfg = settings.SQLSERVER_CONFIG

    conn_str = (
        f"DRIVER={{{cfg['DRIVER']}}};"
        f"SERVER={cfg['SERVER']},{cfg['PORT']};"
        f"DATABASE={database_name};"
        f"UID={cfg['USER']};"
        f"PWD={cfg['PASSWORD']};"
        "Encrypt=no;"
        "TrustServerCertificate=yes;"
        "Connection Timeout=10;"
    )

    return pyodbc.connect(conn_str)


def consultar_ventas(database_name, fecha_inicio=None, fecha_fin=None):
    query = """
        SELECT TOP 100
            CodigoEstablecimiento,
            IdentificadorTDV,
            NumeroTiquete,
            CodigoVerificacion,
            FechaHoraTiqueteApuesta,
            CodigoEvento,
            FechaHoraEvento,
            TipoApuesta,
            ValorApostado,
            EstadoTiquete,
            FechaRegistro
        FROM coljuegos.DetalleVenta
        WHERE 1 = 1
    """

    params = []

    if fecha_inicio:
        query += " AND FechaRegistro >= ?"
        params.append(fecha_inicio)

    if fecha_fin:
        query += " AND FechaRegistro <= ?"
        params.append(fecha_fin)

    query += " ORDER BY FechaRegistro DESC"

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)

        columns = [column[0] for column in cursor.description]

        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

    finally:
        conn.close()


def consultar_pagos(database_name, fecha_inicio=None, fecha_fin=None):
    query = """
        SELECT TOP 100
            CodigoEstablecimiento,
            IdentificadorTDV,
            NumeroTiqueteGanador,
            CodigoVerificacion,
            FechaHoraPago,
            CodigoEvento,
            FechaHoraEvento,
            TipoApuesta,
            ValorPagadoPremio,
            FechaRegistro
        FROM coljuegos.DetallePago
        WHERE 1 = 1
    """

    params = []

    if fecha_inicio:
        query += " AND FechaRegistro >= ?"
        params.append(fecha_inicio)

    if fecha_fin:
        query += " AND FechaRegistro <= ?"
        params.append(fecha_fin)

    query += " ORDER BY FechaRegistro DESC"

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)

        columns = [column[0] for column in cursor.description]

        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

    finally:
        conn.close()

def consultar_anulaciones(database_name, fecha_inicio=None, fecha_fin=None):
    query = """
        SELECT TOP 100
            CodigoEstablecimiento,
            IdentificadorTDV,
            NumeroTiquete,
            CodigoVerificacion,
            FechaHoraTiqueteApuesta,
            CodigoEvento,
            FechaHoraEvento,
            TipoApuesta,
            ValorApostado,
            EstadoTiquete,
            FechaRegistro
        FROM coljuegos.DetalleVenta
        WHERE EstadoTiquete = 1
    """

    params = []

    if fecha_inicio:
        query += " AND FechaRegistro >= ?"
        params.append(fecha_inicio)

    if fecha_fin:
        query += " AND FechaRegistro <= ?"
        params.append(fecha_fin)

    query += " ORDER BY FechaRegistro DESC"

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)

        columns = [col[0] for col in cursor.description]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return rows

    finally:
        conn.close()

def consultar_auditoria(database_name, fecha_inicio=None, fecha_fin=None):
    query = """
        SELECT TOP 100
            TipoRegistro,
            LlaveRegistro,
            EstadoProceso,
            Mensaje,
            FechaProceso
        FROM coljuegos.AuditoriaReplica
        WHERE 1 = 1
    """

    params = []

    if fecha_inicio:
        query += " AND FechaProceso >= ?"
        params.append(fecha_inicio)

    if fecha_fin:
        query += " AND FechaProceso <= ?"
        params.append(fecha_fin)

    query += " ORDER BY FechaProceso DESC"

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query, params)

        columns = [c[0] for c in cursor.description]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return rows
    finally:
        conn.close()

def consultar_establecimientos(database_name):
    query = """
        SELECT
            CodigoEstablecimiento,
            MIN(IdentificadorTDV) AS IdentificadorTDV,
            COUNT(*) AS CantidadVentas,
            MAX(FechaRegistro) AS UltimaVenta
        FROM coljuegos.DetalleVenta
        GROUP BY CodigoEstablecimiento
        ORDER BY CodigoEstablecimiento
    """

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query)

        columns = [col[0] for col in cursor.description]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return rows
    finally:
        conn.close()

def consultar_tdv(database_name):
    query = """
        SELECT
            CodigoEstablecimiento,
            IdentificadorTDV,
            COUNT(*) AS CantidadVentas,
            MAX(FechaRegistro) AS UltimaActividad
        FROM coljuegos.DetalleVenta
        GROUP BY
            CodigoEstablecimiento,
            IdentificadorTDV
        ORDER BY
            CodigoEstablecimiento,
            IdentificadorTDV
    """

    conn = get_connection(database_name)

    try:
        cursor = conn.cursor()
        cursor.execute(query)

        columns = [col[0] for col in cursor.description]
        rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

        return rows
    finally:
        conn.close()