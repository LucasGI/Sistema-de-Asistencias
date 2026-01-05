import sys
from parser import parsear_txt
from calculos import construir_semana, detectar_viernes_pago
from vistas import mostrar_todos, buscar_empleado, mostrar_alertas


def menu_main(data):
    print(f"\nSistema cargado ({len(data)} empleados)\n")

    while True:
        print("MENU PRINCIPAL")
        print("1 - Mostrar todas las asistencias")
        print("2 - Buscar empleado")
        print("3 - Ver alertas generales")
        print("0 - Salir")

        op = input("> ").strip()

        if op == "1":
            mostrar_todos(data)
        elif op == "2":
            buscar_empleado(data)
        elif op == "3":
            mostrar_alertas(data)
        elif op == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida\n")


def main():
    if len(sys.argv) < 2:
        print("Arrastrá el archivo TXT al programa")
        return

    path = sys.argv[1]
    data_cruda = parsear_txt(path)

    viernes_pago = detectar_viernes_pago(data_cruda)
    if not viernes_pago:
        print("No se pudo detectar viernes de pago")
        return

    data = construir_semana(data_cruda, viernes_pago)
    menu_main(data)


if __name__ == "__main__":
    main()
