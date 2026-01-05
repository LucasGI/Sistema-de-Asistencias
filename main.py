import sys
from datetime import date
from parser import parsear_txt
from calculos import construir_semana
from vistas import mostrar_todos


def menu_main(data):
    print(f"\nSistema cargado ({len(data)} empleados)\n")

    while True:
        print("1 - Mostrar todas las asistencias")
        print("0 - Salir")
        op = input("> ").strip()

        if op == "1":
            mostrar_todos(data)
        elif op == "0":
            break
        else:
            print("Opción inválida\n")


def main():
    if len(sys.argv) < 2:
        print("Arrastrá el TXT al programa")
        return

    path = sys.argv[1]
    data_cruda = parsear_txt(path)

    # VIERNES DE PAGO (por ahora fijo)
    viernes_pago = date(2026, 1, 2)

    data = construir_semana(data_cruda, viernes_pago)
    menu_main(data)


if __name__ == "__main__":
    main()



'''
import sys
from difflib import get_close_matches

from parser import (
    validar_txt,
    cargar_txt,
    filtrar_semana_pago,
    agrupar_por_empleado_y_dia
)

from calculos import construir_semana
from vistas import mostrar_empleado, mostrar_todos


# --------------------------------------------------
def buscar_empleado(data):
    nombre = input("Nombre del empleado: ").strip().lower()

    if not nombre:
        print("Nombre vacío.")
        return

    match = get_close_matches(nombre, data.keys(), n=1, cutoff=0.6)

    if not match:
        print("Empleado no encontrado.")
        return

    mostrar_empleado(match[0], data)


# --------------------------------------------------
def menu_main(data, inicio, fin):
    while True:
        print("\n" + "=" * 60)
        print(f"Semana de pago: {inicio} → {fin}")
        print("=" * 60)
        print("1_ Mostrar todas las asistencias")
        print("2_ Buscar por empleado")
        print("0_ Salir")

        op = input("Opción: ").strip()

        if op == "1":
            mostrar_todos(data)
        elif op == "2":
            buscar_empleado(data)
        elif op == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida")


# --------------------------------------------------
def main():
    if len(sys.argv) < 2:
        print("Arrastrá el archivo .txt sobre el programa")
        return

    path = sys.argv[1]

    # 1️⃣ Validar archivo
    try:
        validar_txt(path)
    except ValueError as e:
        print(f"Error: {e}")
        return

    # 2️⃣ Cargar registros
    try:
        registros = cargar_txt(path)
    except ValueError as e:
        print(f"Error: {e}")
        return

    # 3️⃣ Filtrar semana de pago
    try:
        registros, inicio, fin = filtrar_semana_pago(registros)
    except ValueError as e:
        print(f"Error: {e}")
        return

    # 4️⃣ Agrupar y calcular
    agrupados = agrupar_por_empleado_y_dia(registros)
    data = construir_semana(agrupados, fin)


    # 5️⃣ Menú principal
    menu_main(data, inicio, fin)


# --------------------------------------------------
if __name__ == "__main__":
    main()
'''