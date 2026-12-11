from decimal import Decimal
import pytest
from base_datos import SALDOS_DB
from eco_pay import procesar_pago, CODIGO_DEMO


def test_verificacion_parametros():
    res = procesar_pago(100, "CTA-001-TEST", "CTA-002", codigo_validacion=CODIGO_DEMO)
    assert res["cuenta"] == "CTA-001-TEST"
    assert SALDOS_DB["CTA-001-TEST"] == Decimal("400.00")


def test_verificacion_codigo_vacio():
    antes = SALDOS_DB.copy()
    with pytest.raises(ValueError):
        procesar_pago(50, "CTA-001", "CTA-002", codigo_validacion="")
    assert SALDOS_DB == antes
