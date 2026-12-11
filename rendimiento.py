"""Carga secuencial de 500 transferencias reales sobre la base simulada."""
import json
from decimal import Decimal
from time import perf_counter
from base_datos import SALDOS_DB, reiniciar_saldos
from eco_pay import procesar_pago, CODIGO_DEMO


def medir_carga():
    reiniciar_saldos()
    total_inicial = sum(SALDOS_DB.values())
    ids = set()
    inicio = perf_counter()
    for i in range(500):
        # Alternar evita agotar el saldo sin reiniciar la BD durante la carga.
        origen, destino = ("CTA-001", "CTA-002") if i % 2 == 0 else ("CTA-002", "CTA-001")
        pago = procesar_pago(10, origen, destino, codigo_validacion=CODIGO_DEMO)
        if pago["estado"] != "APROBADO":
            raise RuntimeError("La transacción no fue aprobada.")
        ids.add(pago["transaccion_id"])
    segundos = perf_counter() - inicio
    promedio_ms = segundos / 500 * 1000
    return {"transacciones": 500, "ids_unicos": len(ids),
            "tiempo_total_s": segundos, "promedio_ms": promedio_ms,
            "umbral_docente_ms": 1.0, "cumple_umbral": promedio_ms < 1.0,
            "saldo_conservado": sum(SALDOS_DB.values()) == total_inicial,
            "saldos_finales_correctos": SALDOS_DB["CTA-001"] == Decimal("500.00")
                and SALDOS_DB["CTA-002"] == Decimal("50.00")}


if __name__ == "__main__":
    print(json.dumps(medir_carga(), indent=2, ensure_ascii=False))
