
# SISTEMA INTEGRADO DE MONITOREO Y CONTROL INDUSTRIAL
# Programa principal de integración

from YiselGomez.control_baterias import ejecutar_control_baterias
from YiselGomez.consulta_tuf2000m import ejecutar_consulta_tuf2000m

from WilmanPiedrahita.control_presion import ejecutar_control_presion
from WilmanPiedrahita.consulta_mpu6050 import ejecutar_consulta_mpu6050

from NathalyPinedo.control_temperatura import (
    ejecutar_control_temperatura
)
from NathalyPinedo.consulta_bme680 import ejecutar_consulta_bme680


def mostrar_menu():
    """Muestra las opciones disponibles del sistema."""

    print("\n==============================================")
    print("     SISTEMA INTEGRADO DE MONITOREO INDUSTRIAL")
    print("==============================================")
    print("1. Control y monitoreo de baterías")
    print("2. Control de presión de gas")
    print("3. Control de temperatura del autoclave")
    print("4. Consulta de registros TUF-2000M")
    print("5. Consulta de registros MPU6050")
    print("6. Consulta de registros BME680")
    print("0. Salir")
    print("==============================================")


def ejecutar_sistema():
    """Coordina la ejecución de los módulos del sistema."""

    opciones = {
        "1": ejecutar_control_baterias,
        "2": ejecutar_control_presion,
        "3": ejecutar_control_temperatura,
        "4": ejecutar_consulta_tuf2000m,
        "5": ejecutar_consulta_mpu6050,
        "6": ejecutar_consulta_bme680
    }

    while True:
        mostrar_menu()
        seleccion = input("Seleccione una opción: ").strip()

        if seleccion == "0":
            print("\nSistema integrado finalizado.")
            break

        funcion = opciones.get(seleccion)

        if funcion is not None:
            print("\nIniciando módulo seleccionado...\n")
            funcion()
        else:
            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    ejecutar_sistema()
