from decimal import Decimal
import pytest
from base_datos import SALDOS_DB
from eco_pay import CODIGO_DEMO
from interfaz import flujo_usuario


def test_flujo_e2e_matricula():
    respuesta = flujo_usuario("50.00", "CTA-001", "CTA-002", CODIGO_DEMO)
    assert respuesta.startswith("APROBADO | USD 50.00 | CTA-001 -> CTA-002")
    assert "Saldo origen: USD 450.00 | TXN-" in respuesta
    assert SALDOS_DB["CTA-001"] == Decimal("450.00")
    assert SALDOS_DB["CTA-002"] == Decimal("100.00")


@pytest.mark.parametrize("monto,codigo", [("abc", CODIGO_DEMO), ("501", CODIGO_DEMO),
                                            ("50", ""), ("0", CODIGO_DEMO)])
def test_flujo_rechazado(monto, codigo):
    antes = SALDOS_DB.copy()
    assert flujo_usuario(monto, "CTA-001", "CTA-002", codigo).startswith("RECHAZADO |")
    assert SALDOS_DB == antes
