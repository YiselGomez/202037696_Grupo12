# ESCENARIO 1: Consulta de registros del sensor BME680

MAX_INTENTOS = 3

MAPA_BME680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90}
}


def ejecutar_consulta_bme680():
    """Ejecuta el sistema de consulta de registros BME680."""

    intentos = 0

    print("--- SISTEMA DE CONSULTA DE REGISTROS BME680 (I2C) ---")

    while intentos < MAX_INTENTOS:
        registro = input(
            "\nIngrese la dirección hexadecimal del registro "
            "(ej. 0x60, 0x61, 0x62): "
        ).strip()

        # Consultar el registro de forma segura
        datos = MAPA_BME680.get(registro)

        if datos is not None:
            print(
                f"\n[ÉXITO] Registro encontrado "
                f"en la dirección {registro}:"
            )
            print(
                f"   • Estado de activación (status): "
                f"{datos.get('status')}"
            )
            print(
                f"   • Valor de calibración (calib_val): "
                f"{datos.get('calib_val')}"
            )
            print(
                f"   • Límite operativo (limit): "
                f"{datos.get('limit')}"
            )
            break

        intentos += 1
        print(
            f"[ADVERTENCIA] Dirección no registrada. "
            f"Intentos restantes: {MAX_INTENTOS - intentos}"
        )

    if intentos == MAX_INTENTOS:
        print(
            "\n[BLOQUEO DE SEGURIDAD] Se superó el límite de "
            "intentos permitidos. Terminal bloqueada por prevención."
        )


if __name__ == "__main__":
    ejecutar_consulta_bme680()
