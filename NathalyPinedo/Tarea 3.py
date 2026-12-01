def consultar_mapa_bme680():
    # Diccionario anidado estructurado y corregido del Sensor BME680
    mapa_bme680 = {
        "0x60": {"status": True, "calib_val": 12, "limit": 100},
        "0x61": {"status": True, "calib_val": 55, "limit": 200},
        "0x62": {"status": False, "calib_val": 88, "limit": 90}
    }

    intentos = 0
    max_intentos = 3

    print("--- SISTEMA DE CONSULTA DE REGISTROS BME680 (I2C) ---")

    while intentos < max_intentos:
        reg = input(
            "\nIngrese la dirección hexadecimal del registro "
            "(ej. 0x60, 0x61, 0x62): "
        ).strip()

        # Método seguro .get() para prevenir KeyError
        datos = mapa_bme680.get(reg)

        if datos is not None:
            print(f"\n[ÉXITO] Registro encontrado en la dirección {reg}:")
            print(f"   • Estado de activación (status): {datos.get('status')}")
            print(
                f"   • Valor de calibración (calib_val): "
                f"{datos.get('calib_val')}"
            )
            print(f"   • Límite operativo (limit): {datos.get('limit')}")
            break
        else:
            intentos += 1
            print(
                f"[ADVERTENCIA] Dirección no registrada. "
                f"Intentos restantes: {max_intentos - intentos}"
            )

    if intentos == max_intentos:
        print(
            "\n[BLOQUEO DE SEGURIDAD] Se superó el límite de "
            "intentos permitidos. Terminal bloqueada por prevención."
        )


if __name__ == "__main__":
    consultar_mapa_bme680()
