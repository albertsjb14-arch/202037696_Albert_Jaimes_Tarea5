# ==============================================================================
# CURSO: LENGUAJES INTERPRETADOS (202037696)
# TAREA 2: SCRIPT DE CONTROL DE PROCESO INDUSTRIAL
# ==============================================================================

LIMITE_SUPERIOR = 100.0
LIMITE_INFERIOR = 0.0


def evaluar_variable_control(lectura: float) -> str:
    """Evalúa una lectura de proceso frente a los límites operativos."""
    if lectura > LIMITE_SUPERIOR:
        return "ALERTA: Valor por encima del límite superior."
    if lectura < LIMITE_INFERIOR:
        return "ALERTA: Valor por debajo del límite inferior."
    return "ESTADO NORMAL: Lectura dentro del rango operativo."


def ejecutar_control(lecturas: list[float]) -> None:
    """Procesa una secuencia de lecturas y muestra el estado de control."""
    print("--- SISTEMA DE CONTROL DE PROCESO ---")
    for indice, valor in enumerate(lecturas, start=1):
        estado = evaluar_variable_control(valor)
        print(f"Lectura {indice} ({valor}): {estado}")


if __name__ == "__main__":
    muestras_prueba = [25.0, 78.5, 105.2, -3.0, 50.0]
    ejecutar_control(muestras_prueba)