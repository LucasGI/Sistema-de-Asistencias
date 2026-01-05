from datetime import datetime
from collections import defaultdict


def parsear_txt(path):
    """
    Devuelve:
    {
      nombre: {
        fecha: [horas...]
      }
    }
    """
    data = defaultdict(lambda: defaultdict(list))

    with open(path, encoding="utf-8") as f:
        next(f)  # saltear encabezado

        for linea in f:
            linea = linea.strip()
            if not linea:
                continue

            partes = linea.split("\t")
            if len(partes) < 5:
                continue

            nombre = partes[1].strip().upper()

            tiempo_str = partes[3].strip()
            try:
                dt = datetime.strptime(tiempo_str, "%Y-%m-%d     %H:%M:%S")
            except ValueError:
                continue

            fecha = dt.date()
            hora = dt.time()

            data[nombre][fecha].append(hora)

    return data





'''
from datetime import datetime, timedelta
from collections import defaultdict


# -----------------------------------------
def validar_txt(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            lineas = f.readlines()
    except FileNotFoundError:
        raise ValueError("No se pudo abrir el archivo")

    if len(lineas) < 2:
        raise ValueError("El archivo está vacío o incompleto")

    encabezado = lineas[0].lower()
    if "nombre" not in encabezado or "tiempo" not in encabezado:
        raise ValueError("El archivo no es un registro de asistencias válido")

# -----------------------------------------
def cargar_txt(path):
    registros = []

    with open(path, "r", encoding="utf-8") as f:
        next(f)
        for linea in f:
            partes = linea.strip().split("\t")
            if len(partes) < 5:
                continue

            nombre = partes[1].strip().lower()
            try:
                fecha_hora = datetime.strptime(
                    partes[3].strip(),
                    "%Y-%m-%d %H:%M:%S"
                )
            except ValueError:
                continue

            registros.append((nombre, fecha_hora))

    if not registros:
        raise ValueError("No hay marcajes válidos en el archivo")

    return registros

# -----------------------------------------
def filtrar_semana_pago(registros):
    fechas = sorted({fh.date() for _, fh in registros})

    viernes = None
    for f in reversed(fechas):
        if f.weekday() == 4:  # viernes
            viernes = f
            break

    if not viernes:
        raise ValueError("No se encontró un viernes en el archivo")

    inicio = viernes - timedelta(days=6)  # sábado anterior

    filtrados = [
        (n, fh)
        for n, fh in registros
        if inicio <= fh.date() <= viernes
    ]

    return filtrados, inicio, viernes

# -----------------------------------------
def agrupar_por_empleado_y_dia(registros):
    data = defaultdict(lambda: defaultdict(lambda: {
        "fecha": None,
        "horas": []
    }))

    for nombre, fecha_hora in registros:
        dia = traducir_dia(fecha_hora.strftime("%A"))

        data[nombre][dia]["fecha"] = fecha_hora.date()
        data[nombre][dia]["horas"].append(fecha_hora.time())

    return data

# -----------------------------------------
def traducir_dia(dia):
    traduccion = {
        "Monday": "Lunes",
        "Tuesday": "Martes",
        "Wednesday": "Miercoles",
        "Thursday": "Jueves",
        "Friday": "Viernes",
        "Saturday": "Sabado"
    }
    return traduccion.get(dia, dia)
'''