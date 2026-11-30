# ESCENARIO 5: Código Refactorizado
voltios = 20.0  # Valor inicial para la simulación
chequeo_baterias = True
ciclo = 0
MAX_CICLOS = 50

while chequeo_baterias and ciclo < MAX_CICLOS:
    ciclo += 1

    # 1. Condición crítica: sobretensión superior a 30 V
    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    # 2. Condición de descarga (menor a 21 V)
    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    # 3. Rango de flotación (entre 21 y 27.5 V)
    elif 21 <= voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    # 4. Activación del disipador térmico
    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5

print("Monitoreo finalizado.")


