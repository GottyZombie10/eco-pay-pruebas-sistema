"""Flujo de usuario: entrada de texto, procesamiento y respuesta legible."""
from eco_pay import procesar_pago


def flujo_usuario(monto_texto, cuenta_origen, cuenta_destino, codigo_validacion):
    try:
        pago = procesar_pago(monto_texto, cuenta_origen, cuenta_destino,
                             codigo_validacion=codigo_validacion)
    except ValueError as error:
        return f"RECHAZADO | {error}"
    return (f"APROBADO | USD {pago['monto']:.2f} | "
            f"{pago['cuenta_origen']} -> {pago['cuenta_destino']} | "
            f"Saldo origen: USD {pago['saldo_origen']:.2f} | "
            f"{pago['transaccion_id']}")


if __name__ == "__main__":
    print(flujo_usuario(input("Monto: "), input("Cuenta origen: "),
                        input("Cuenta destino: "), input("Código del taller: ")))
