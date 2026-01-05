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


