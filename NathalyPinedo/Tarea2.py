# Escenario 1: Control de Temperatura en Autoclave (Sensor MAX31855)
# Autora: Nathaly Pinedo Solorzano

sistema_activo = True
temperatura = 100  # Temp inicial
tiempo_esteril = 0  # Contador de fase estable

while sistema_activo:
    print(f"Temperatura actual: {temperatura}°C")

    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia - Sensor MAX31855")
        sistema_activo = False
    
    elif temperatura > 121:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1
        tiempo_esteril += 1
        # Después de 10 ciclos estables, termina el proceso normal
        if tiempo_esteril >= 10:
            print("Proceso de esterilización completado con éxito")
            sistema_activo = False

    else:
        print("Estado: Calentando autoclave")
        temperatura += 2
