# ESCENARIO 1: Control de temperatura en autoclave
# Sensor MAX31855
# Autora: Nathaly Pinedo Solorzano

MAX_CICLOS_ESTERILIZACION = 10


def ejecutar_control_temperatura():
    """Ejecuta el control de temperatura del autoclave."""

    sistema_activo = True
    temperatura = 100
    tiempo_esteril = 0

    while sistema_activo:
        print(f"Temperatura actual: {temperatura}°C")

        if temperatura > 130:
            print(
                "ALERTA CRÍTICA: Parada de emergencia - "
                "Sensor MAX31855"
            )
            sistema_activo = False

        elif temperatura > 121:
            print("Estado: Enfriamiento activo")
            temperatura -= 3

        elif 115 <= temperatura <= 121:
            print("Estado: Fase estable de esterilización")
            temperatura += 1
            tiempo_esteril += 1

            # Finalizar después de 10 ciclos estables
            if tiempo_esteril >= MAX_CICLOS_ESTERILIZACION:
                print("Proceso de esterilización completado con éxito")
                sistema_activo = False

        else:
            print("Estado: Calentando autoclave")
            temperatura += 2


if __name__ == "__main__":
    ejecutar_control_temperatura()
