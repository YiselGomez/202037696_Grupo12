
# ESCENARIO 3: Consulta de registros Modbus TUF-2000M

MAX_INTENTOS = 3

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

nombres_registros = {
    "0x01": "Caudal Instantáneo",
    "0x03": "Velocidad del Fluido",
    "0x09": "Totalizador Positivo"
}


def ejecutar_consulta_tuf2000m():
    """Consulta registros Modbus por direccion o nombre."""

    intentos = 0

    while intentos < MAX_INTENTOS:
        consulta = input(
            "Ingrese una direccion hexadecimal o nombre del registro "
            "(o 'salir'): "
        ).strip()

        if consulta.lower() == "salir":
            print("Consulta finalizada.")
            break

        direccion = consulta.lower()

        if direccion not in modbus_tuf:
            for clave, nombre in nombres_registros.items():
                if consulta.lower() == nombre.lower():
                    direccion = clave
                    break

        registro = modbus_tuf.get(direccion)

        if registro is not None:
            print("\nRegistro encontrado:")
            print(f"Direccion: {direccion}")
            print(f"Unidad: {registro.get('unit', 'No disponible')}")
            print(
                f"Multiplicador: "
                f"{registro.get('multiplier', 'No disponible')}"
            )
            print(
                f"Tipo de registro: "
                f"{registro.get('modbus_type', 'No disponible')}"
            )
            break

        intentos += 1
        print(
            f"Registro no encontrado. "
            f"Intento {intentos} de {MAX_INTENTOS}."
        )

    if intentos == MAX_INTENTOS:
        print("Limite de intentos alcanzado. Programa finalizado.")


if __name__ == "__main__":
    ejecutar_consulta_tuf2000m()
