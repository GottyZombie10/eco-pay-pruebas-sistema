import json
from rendimiento import medir_carga


def test_rendimiento_carga():
    resultado = medir_carga()
    print("\nCARGA_RESULTADO=" + json.dumps(resultado))
    assert resultado["transacciones"] == 500
    assert resultado["ids_unicos"] == 500
    assert resultado["saldo_conservado"]
    assert resultado["saldos_finales_correctos"]
    assert resultado["cumple_umbral"], "Supera el objetivo docente de 1 ms; revisar entorno y código."
