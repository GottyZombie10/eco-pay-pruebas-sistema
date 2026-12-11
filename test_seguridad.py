"""Alternativa dinámica a Bandit permitida por la guía: rechazar entradas maliciosas."""
import pytest
from base_datos import SALDOS_DB
from eco_pay import procesar_pago, CODIGO_DEMO

ATAQUES = ["' OR '1'='1", "CTA-001'; DROP TABLE cuentas;--",
           "<script>alert(1)</script>", "../../etc/passwd",
           "__import__('os').system('echo ataque')", "CTA-001\n", "A" * 1000]


@pytest.mark.parametrize("entrada", ATAQUES)
@pytest.mark.parametrize("campo", ["monto", "cuenta_origen", "cuenta_destino", "codigo_validacion"])
def test_entrada_maliciosa_rechazada_sin_mutacion(entrada, campo):
    datos = dict(monto=10, cuenta_origen="CTA-001", cuenta_destino="CTA-002",
                 codigo_validacion=CODIGO_DEMO)
    datos[campo] = entrada
    antes = SALDOS_DB.copy()
    with pytest.raises(ValueError):
        procesar_pago(**datos)
    assert SALDOS_DB == antes
