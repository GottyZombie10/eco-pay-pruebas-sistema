"""Base de datos simulada en memoria. Los saldos se reinician al iniciar."""
from decimal import Decimal
from threading import RLock
from validaciones import validar_cuenta, validar_monto

SALDOS_DB = {}
_lock = RLock()


def reiniciar_saldos():
    with _lock:
        SALDOS_DB.clear()
        SALDOS_DB.update({"CTA-001": Decimal("500.00"),
                          "CTA-002": Decimal("50.00"),
                          "CTA-001-TEST": Decimal("500.00")})


def transferir_saldo(cuenta_origen, cuenta_destino, monto):
    """Comprueba todas las condiciones antes de modificar ambos saldos."""
    origen = validar_cuenta(cuenta_origen)
    destino = validar_cuenta(cuenta_destino)
    valor = validar_monto(monto)
    with _lock:
        if origen == destino:
            raise ValueError("Las cuentas deben ser diferentes.")
        if origen not in SALDOS_DB or destino not in SALDOS_DB:
            raise ValueError("Cuenta inexistente.")
        if SALDOS_DB[origen] < valor:
            raise ValueError("Saldo insuficiente.")
        SALDOS_DB[origen] -= valor
        SALDOS_DB[destino] += valor
        return {"saldo_origen": SALDOS_DB[origen], "saldo_destino": SALDOS_DB[destino]}


reiniciar_saldos()
