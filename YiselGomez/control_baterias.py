# ESCENARIO 5: Control y monitoreo de baterias

MAX_CICLOS = 50


def ejecutar_control_baterias():
    """Ejecuta la simulacion de control y proteccion de baterias."""
    voltios = 20.0
    chequeo_baterias = True
    ciclo = 0

    while chequeo_baterias and ciclo < MAX_CICLOS:
        ciclo += 1

        # 1. Condicion critica: sobretension superior a 30 V
        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False

        # 2. Condicion de descarga: menor a 21 V
        elif voltios < 21:
            print("Proteccion: Desconexion de carga por descarga")
            voltios += 1.0

        # 3. Rango de flotacion: entre 21 y 27.5 V
        elif 21 <= voltios <= 27.5:
            print("Proteccion: Sistema operativo en flotacion")
            voltios += 0.2

        # 4. Activacion del disipador termico
        else:
            print("Proteccion: Disipador termico activado")
            voltios -= 1.5

    print("Monitoreo finalizado.")


if __name__ == "__main__":
    ejecutar_control_baterias()

