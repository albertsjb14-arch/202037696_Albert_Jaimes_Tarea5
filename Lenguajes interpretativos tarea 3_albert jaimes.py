# ==============================================================================
# CURSO: LENGUAJES INTERPRETADOS (202037696)
# TAREA 3: MAPEO DE DATASHEETS A DICCIONARIOS
# ESCENARIO 1: SENSOR DE CALIDAD DE AIRE INDUSTRIAL (BME680 - PROTOCOLO I2C)
# ==============================================================================

# ------------------------------------------------------------------------------
# PASO 3: DICCIONARIO ANIDADO REESTRUCTURADO Y CORREGIDO
# ------------------------------------------------------------------------------
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# ------------------------------------------------------------------------------
# PASO 4: PROGRAMACIÓN DEL SCRIPT DE CONSULTA SEGURA (.get())
# ------------------------------------------------------------------------------
MAX_INTENTOS = 3
intentos = 0

print("==================================================")
print("   SISTEMA DE CONSULTA DE REGISTROS - BME680     ")
print("==================================================")

while intentos < MAX_INTENTOS:
    
    direccion = input(f"\n[Intento {intentos + 1}/{MAX_INTENTOS}] Ingrese la dirección hexadecimal del registro (ej. 0x60, 0x61, 0x62): ").strip().lower()
    
    # Búsqueda segura usando el método .get() para evitar KeyErrors
    registro = mapa_bme680.get(direccion)
    
    if registro is not None:
        print(f"\n[ÉXITO] Registro '{direccion}' localizado correctamente:")
        print(f"  • Estado de activación (status) : {registro.get('status')}")
        print(f"  • Valor de calibración (calib_val): {registro.get('calib_val')}")
        print(f"  • Límite operativo (limit)       : {registro.get('limit')}")
        break  # Se rompe el ciclo tras una consulta exitosa
    else:
        intentos += 1
        print(f"[ERROR] La dirección '{direccion}' no existe en la memoria del sensor.")
        if intentos < MAX_INTENTOS:
            print(f"Le quedan {MAX_INTENTOS - intentos} intento(s) disponible(s).")
        else:
            print("\n[ALERTA] Ha alcanzado el límite máximo de intentos permitidos. Consulta finalizada.")