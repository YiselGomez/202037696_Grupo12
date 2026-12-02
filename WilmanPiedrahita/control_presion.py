# ESCENARIO 2: Control de presion en red de gas natural
# Transductor XMLP010BC71F

MAX_LECTURAS = 10


def ejecutar_control_presion():
    """Ejecuta la simulacion de dosificacion de presion en la red."""

    presion = float(input("Ingrese la presion inicial en Bar: "))

    for lectura in range(MAX_LECTURAS):
        print(f"\nLectura {lectura + 1}: {presion:.2f} Bar")

        if presion >= 6.0:
            print("CRITICO: Ruptura inminente. Abortar.")
            break

        elif presion < 2.0:
            print("Accion: Inyectando presion a la red")
            presion += 0.5

        elif 2.0 <= presion <= 4.5:
            print("Accion: Flujo nominal estabilizado")
            presion += 0.1

        else:
            print("Accion: Purga de emergencia abierta")
            presion -= 0.8


if __name__ == "__main__":
    ejecutar_control_presion()
