from decimal import Decimal
import pytest
from base_datos import SALDOS_DB, transferir_saldo
from eco_pay import procesar_pago, CODIGO_DEMO


def pagar(monto, origen="CTA-001", destino="CTA-002"):
    return procesar_pago(monto, origen, destino, codigo_validacion=CODIGO_DEMO)


def test_integracion_pago_exitoso():
    total = sum(SALDOS_DB.values())
    pago = pagar(200)
    assert pago["estado"] == "APROBADO"
    assert SALDOS_DB["CTA-001"] == Decimal("300.00")
    assert SALDOS_DB["CTA-002"] == Decimal("250.00")
    assert sum(SALDOS_DB.values()) == total


@pytest.mark.parametrize("monto,origen,destino", [
    (501, "CTA-001", "CTA-002"), (10, "CTA-999", "CTA-002"),
    (10, "CTA-001", "CTA-999"), (10, "CTA-001", "CTA-001")])
def test_rechazo_no_modifica_saldos(monto, origen, destino):
    antes = SALDOS_DB.copy()
    with pytest.raises(ValueError):
        pagar(monto, origen, destino)
    assert SALDOS_DB == antes


def test_pago_con_saldo_exacto():
    pagar(500)
    assert SALDOS_DB["CTA-001"] == Decimal("0.00")
    assert SALDOS_DB["CTA-002"] == Decimal("550.00")


def test_precision_decimal():
    for _ in range(3):
        pagar("0.10")
    assert SALDOS_DB["CTA-001"] == Decimal("499.70")
    assert SALDOS_DB["CTA-002"] == Decimal("50.30")


def test_base_datos_rechaza_debito_negativo():
    antes = SALDOS_DB.copy()
    with pytest.raises(ValueError):
        transferir_saldo("CTA-001", "CTA-002", -10)
    assert SALDOS_DB == antes
