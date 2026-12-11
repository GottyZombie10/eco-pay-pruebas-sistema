"""Validación estricta de entradas; no ejecuta ni interpreta texto recibido."""
import re
from decimal import Decimal, InvalidOperation


def validar_monto(monto):
    if isinstance(monto, bool) or not isinstance(monto, (int, float, str, Decimal)):
        raise ValueError("El monto debe ser numérico.")
    if isinstance(monto, str) and not re.fullmatch(r"[0-9]{1,5}(?:\.[0-9]{1,2})?", monto):
        raise ValueError("Use un monto decimal con hasta dos decimales.")
    try:
        valor = Decimal(str(monto))
    except (InvalidOperation, ValueError):
        raise ValueError("El monto debe ser numérico.") from None
    if not valor.is_finite() or not Decimal("0") < valor <= Decimal("10000"):
        raise ValueError("El monto debe ser mayor que 0 y menor o igual a 10000.")
    if valor != valor.quantize(Decimal("0.01")):
        raise ValueError("El monto admite hasta dos decimales.")
    return valor.quantize(Decimal("0.01"))


def validar_cuenta(cuenta):
    if not isinstance(cuenta, str) or not re.fullmatch(r"CTA-[0-9]{3}(?:-TEST)?", cuenta):
        raise ValueError("Cuenta inválida: use CTA-001 o CTA-001-TEST.")
    return cuenta
