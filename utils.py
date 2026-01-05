from datetime import time

DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado"]

HORA_ENTRADA = time(8, 30)
HORA_SALIDA = time(16, 30)


'''
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado"]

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

def formatear_timedelta(td):
    total_min = int(td.total_seconds() // 60)
    horas = total_min // 60
    minutos = total_min % 60
    return f"{horas:02d}:{minutos:02d}"
'''