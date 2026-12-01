# ESCENARIO 3: Código auditado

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

max_intentos = 3
intentos = 0

while intentos < max_intentos:
    consulta = input(
        "Ingrese una dirección hexadecimal o nombre del registro (o 'salir'): "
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
        print(f"Dirección: {direccion}")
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
    else:
        intentos += 1
        print(
            f"Registro no encontrado. "
            f"Intento {intentos} de {max_intentos}."
        )

if intentos == max_intentos:
    print("Límite de intentos alcanzado. Programa finalizado.")
