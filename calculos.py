from datetime import timedelta
from utils import DIAS, HORA_ENTRADA, HORA_SALIDA


def hora_a_min(h):
    return h.hour * 60 + h.minute


def minutos_a_hhmm(mins):
    return f"{mins // 60:02}:{mins % 60:02}"


def calcular_extra(salida):
    return max(0, hora_a_min(salida) - hora_a_min(HORA_SALIDA))


def construir_semana(data_cruda, viernes_pago):
    data = {}
    viernes_anterior = viernes_pago - timedelta(days=7)

    for nombre, fechas in data_cruda.items():
        emp = {
            "HorasAcarreadas": 0,
            "HorasExtraPeriodo": 0,
            "HorasExtraAPagar": 0,
            "Presentismo": "OK",
            "Alertas": []
        }

        for d in DIAS:
            emp[d] = "Ausente"

        faltas = 0
        tardes = 0

        for fecha, horas in fechas.items():
            dia = DIAS[fecha.weekday()]
            horas.sort()

            entrada = horas[0]
            salida = horas[-1]

            # viernes anterior → horas acarreadas
            if fecha == viernes_anterior and dia == "Viernes":
                emp["HorasAcarreadas"] += calcular_extra(salida)
                continue

            # viernes actual → solo presencia
            if fecha == viernes_pago and dia == "Viernes":
                emp["Viernes"] = {"estado": "Presente"}
                continue

            # lunes a jueves
            if dia in ["Lunes", "Martes", "Miercoles", "Jueves"]:
                emp[dia] = {
                    "entrada": entrada.strftime("%H:%M"),
                    "salida": salida.strftime("%H:%M"),
                    "tarde": "SI" if entrada > HORA_ENTRADA else "NO"
                }

                if entrada > HORA_ENTRADA:
                    tardes += 1

                extra = calcular_extra(salida)
                emp[dia]["extra"] = minutos_a_hhmm(extra)
                emp["HorasExtraPeriodo"] += extra

        # faltas
        for d in ["Lunes", "Martes", "Miercoles", "Jueves"]:
            if emp[d] == "Ausente":
                faltas += 1
                emp["Presentismo"] = "NO"

        # alertas
        if faltas >= 2:
            emp["Alertas"].append(f"⚠ Muchas faltas ({faltas})")
        if tardes >= 3:
            emp["Alertas"].append(f"⚠ Muchas llegadas tarde ({tardes})")

        emp["HorasExtraAPagar"] = emp["HorasAcarreadas"] + emp["HorasExtraPeriodo"]

        emp["HorasAcarreadas"] = minutos_a_hhmm(emp["HorasAcarreadas"])
        emp["HorasExtraPeriodo"] = minutos_a_hhmm(emp["HorasExtraPeriodo"])
        emp["HorasExtraAPagar"] = minutos_a_hhmm(emp["HorasExtraAPagar"])

        data[nombre] = emp

    return data

def detectar_viernes_pago(data_cruda):
    """
    Devuelve el último viernes encontrado en el archivo
    """
    viernes = None

    for fechas in data_cruda.values():
        for fecha in fechas:
            if fecha.weekday() == 4:  # viernes
                if viernes is None or fecha > viernes:
                    viernes = fecha

    return viernes



