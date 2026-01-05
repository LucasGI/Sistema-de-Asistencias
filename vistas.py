from utils import DIAS

ANCHO = 12


def cell(v):
    return str(v).center(ANCHO)


def mostrar_empleado(nombre, data):
    emp = data[nombre]

    print("\n" + "-" * 120)
    print(nombre.center(120))
    print("-" * 120)

    print(f"Horas acarreadas viernes anterior: {emp['HorasAcarreadas']}")
    print(f"Horas extra del período (lun-jue): {emp['HorasExtraPeriodo']}")
    print(f"Horas extra a pagar este viernes: {emp['HorasExtraAPagar']}")
    print(f"Presentismo: {emp['Presentismo']}")

    if emp["Alertas"]:
        print("ALERTAS:")
        for a in emp["Alertas"]:
            print(f"  {a}")

    print()

    print("".ljust(18), end="")
    for d in DIAS:
        print(cell(d), end="")
    print()

    filas = ["entrada", "salida", "extra", "tarde"]

    for fila in filas:
        print(fila.capitalize().ljust(18), end="")
        for d in DIAS:
            if d == "Viernes":
                estado = emp[d]["estado"] if emp[d] != "Ausente" else "Ausente"
                print(cell(estado), end="")
            elif emp[d] == "Ausente":
                print(cell("Ausente"), end="")
            else:
                print(cell(emp[d].get(fila, "—")), end="")
        print()

    print("-" * 120)


def mostrar_todos(data):
    for nombre in sorted(data):
        mostrar_empleado(nombre, data)


'''
from utils import DIAS

ANCHO = 12

def cell(valor):
    return str(valor).center(ANCHO)


def mostrar_empleado(nombre, data):
    emp = data[nombre]

    print("\n" + "-" * 120)
    print(nombre.upper().center(120))
    print("-" * 120)

    print(f"Presentismo: {emp['Presentismo']}")
    print(f"Horas extra reales: {emp['HorasExtraReales']}")
    print(f"Horas extra a pagar: {emp['HorasExtraPagables']}")

    if emp["Alertas"]:
        print("ALERTAS:")
        for alerta in emp["Alertas"]:
            print(f"  {alerta}")

    print()

    # encabezado
    print("".ljust(18), end="")
    for d in DIAS:
        print(cell(d), end="")
    print()

    filas = [
        ("Entrada", "entrada"),
        ("Salida", "salida"),
        ("Extra real", "extra_real"),
        ("Extra pag.", "extra_pagable"),
        ("Tarde", "tarde"),
    ]

    for titulo, campo in filas:
        print(titulo.ljust(18), end="")
        for d in DIAS:
            if emp[d] == "Ausente":
                print(cell("Ausente"), end="")
            else:
                print(cell(emp[d][campo]), end="")
        print()

    print("-" * 120)


def mostrar_todos(data):
    for nombre in sorted(data.keys()):
        mostrar_empleado(nombre, data)
'''