from decimal import Decimal
from unittest.mock import patch
import pytest
from eco_pay import procesar_pago, CODIGO_DEMO


@pytest.fixture
def transferencia_simulada():
    with patch("eco_pay.base_datos.transferir_saldo", return_value={
        "saldo_origen": Decimal("350.00"), "saldo_destino": Decimal("200.00")
    }) as transferencia:
        yield transferencia


def pagar(monto=150, origen="CTA-001", destino="CTA-002", codigo=CODIGO_DEMO):
    return procesar_pago(monto, origen, destino, codigo_validacion=codigo)


def test_pago_exitoso(transferencia_simulada):
    pago = pagar()
    assert pago["estado"] == "APROBADO"
    assert pago["monto"] == Decimal("150.00")
    assert pago["cuenta"] == "CTA-001"
    assert pago["cuenta_destino"] == "CTA-002"
    transferencia_simulada.assert_called_once_with("CTA-001", "CTA-002", Decimal("150.00"))


@pytest.mark.parametrize("monto", [0, -50, 10000.01, "abc", None, True,
                                      float("nan"), float("inf"), 1.001])
def test_monto_invalido(monto, transferencia_simulada):
    with pytest.raises(ValueError):
        pagar(monto=monto)
    transferencia_simulada.assert_not_called()


@pytest.mark.parametrize("monto", [0.01, 10000, "150.25", Decimal("1.10")])
def test_limites_validos(monto, transferencia_simulada):
    assert pagar(monto=monto)["monto"] == Decimal(str(monto))


@pytest.mark.parametrize("cuenta", ["", "   ", None, 123, "XYZ"])
@pytest.mark.parametrize("campo", ["origen", "destino"])
def test_cuentas_invalidas(cuenta, campo, transferencia_simulada):
    with pytest.raises(ValueError):
        pagar(**{campo: cuenta})
    transferencia_simulada.assert_not_called()


@pytest.mark.parametrize("codigo", ["", "INCORRECTO", None, 2026])
def test_codigo_invalido(codigo, transferencia_simulada):
    with pytest.raises(ValueError, match="Código"):
        pagar(codigo=codigo)
    transferencia_simulada.assert_not_called()


def test_no_permite_misma_cuenta(transferencia_simulada):
    with pytest.raises(ValueError, match="diferentes"):
        pagar(destino="CTA-001")
    transferencia_simulada.assert_not_called()


def test_identificadores_distintos(transferencia_simulada):
    assert pagar()["transaccion_id"] != pagar()["transaccion_id"]
