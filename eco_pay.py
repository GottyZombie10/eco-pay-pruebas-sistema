"""ECO-Pay: adaptación del Colab docente con cuenta destino y saldos integrados."""
from uuid import uuid4
import base_datos
from validaciones import validar_cuenta, validar_monto

# Valor público del taller: simula una verificación, no es una credencial real.
CODIGO_DEMO = "CODIGO_ECO2026"


def procesar_pago(monto, cuenta_origen, cuenta_destino, *, codigo_validacion):
    """Aprueba únicamente después de validar y transferir el saldo.

    Los tres primeros argumentos siguen el PDF. El código del Colab se pasa
    explícitamente por nombre para evitar confundirlo con la cuenta destino.
    """
    if not isinstance(codigo_validacion, str) or codigo_validacion != CODIGO_DEMO:
        raise ValueError("Código de verificación inválido.")
    valor = validar_monto(monto)
    origen = validar_cuenta(cuenta_origen)
    destino = validar_cuenta(cuenta_destino)
    if origen == destino:
        raise ValueError("Las cuentas deben ser diferentes.")
    identificador = f"TXN-{uuid4().hex}"
    saldos = base_datos.transferir_saldo(origen, destino, valor)
    return {"estado": "APROBADO", "monto": valor, "cuenta": origen,
            "cuenta_origen": origen, "cuenta_destino": destino,
            "transaccion_id": identificador, **saldos}
