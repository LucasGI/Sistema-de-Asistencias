from utils import DIAS
from difflib import get_close_matches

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

def buscar_empleado(data):
    nombre = input("Nombre del empleado: ").strip().upper()

    if not nombre:
        print("Nombre vacío")
        return

    coincidencias = get_close_matches(nombre, data.keys(), n=5, cutoff=0.5)

    if not coincidencias:
        print("No se encontraron empleados")
        return

    if len(coincidencias) == 1:
        mostrar_empleado(coincidencias[0], data)
        return

    print("\nCoincidencias:")
    for i, n in enumerate(coincidencias, 1):
        print(f"{i} - {n}")

    try:
        op = int(input("Elegí uno: "))
        mostrar_empleado(coincidencias[op - 1], data)
    except:
        print("Opción inválida")

def mostrar_alertas(data):
    print("\n" + "-" * 80)
    print("ALERTAS GENERALES".center(80))
    print("-" * 80)

    hay = False

    for nombre, emp in data.items():
        if emp["Alertas"]:
            hay = True
            print(f"\n{nombre}")
            for a in emp["Alertas"]:
                print(f"  {a}")

    if not hay:
        print("\nNo hay alertas")
