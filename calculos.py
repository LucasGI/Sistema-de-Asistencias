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





'''
from datetime import datetime, time, timedelta
from utils import DIAS, formatear_timedelta


HORARIO_ENTRADA = time(8, 30)
HORARIO_SALIDA = time(16, 30)


def llegada_tarde(entrada):
    return entrada > HORARIO_ENTRADA


def calcular_horas_extra(salida):
    if salida <= HORARIO_SALIDA:
        return timedelta()

    return (
        datetime.combine(datetime.today(), salida) -
        datetime.combine(datetime.today(), HORARIO_SALIDA)
    )


def detectar_alertas(semana):
    faltas = 0
    tardanzas = 0

    for d in DIAS:
        if semana[d] == "Ausente":
            faltas += 1
        else:
            if semana[d]["tarde"] == "SI":
                tardanzas += 1

    alertas = []

    if faltas >= 2:
        alertas.append(f"⚠ Muchas faltas ({faltas})")

    if tardanzas >= 3:
        alertas.append(f"⚠ Muchas llegadas tarde ({tardanzas})")

    return alertas


def calcular_presentismo(semana):
    for d in DIAS[:5]:  # lunes a viernes
        if semana[d] == "Ausente":
            return "NO"
    return "OK"


def construir_semana(agrupados, viernes_pago):
    """
    Convierte fichadas crudas en información semanal de RRHH
    """
    resultado = {}

    for nombre, dias in agrupados.items():
        semana = {}
        extra_real_total = timedelta()
        extra_pagable_total = timedelta()

        for dia in DIAS:
            # ---------------- Ausente ----------------
            if dia not in dias:
                semana[dia] = "Ausente"
                continue

            info = dias[dia]
            fecha = info["fecha"]
            horas = sorted(info["horas"])

            entrada = horas[0]
            salida = horas[-1]

            # ---------------- Cálculos ----------------
            tarde = "SI" if llegada_tarde(entrada) else "NO"
            extra_real = calcular_horas_extra(salida)

            # 🔑 regla de pago
            if fecha == viernes_pago:
                extra_pagable = timedelta()
            else:
                extra_pagable = extra_real

            extra_real_total += extra_real
            extra_pagable_total += extra_pagable

            semana[dia] = {
                "entrada": entrada.strftime("%H:%M"),
                "salida": salida.strftime("%H:%M"),
                "extra_real": formatear_timedelta(extra_real),
                "extra_pagable": formatear_timedelta(extra_pagable),
                "tarde": tarde
            }

        # ---------------- Resúmenes ----------------
        semana["HorasExtraReales"] = formatear_timedelta(extra_real_total)
        semana["HorasExtraPagables"] = formatear_timedelta(extra_pagable_total)
        semana["Presentismo"] = calcular_presentismo(semana)
        semana["Alertas"] = detectar_alertas(semana)

        resultado[nombre] = semana

    return resultado
'''