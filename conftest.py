"""Cada prueba recibe saldos limpios: sin dependencia del orden de ejecución."""
import pytest
from base_datos import reiniciar_saldos


@pytest.fixture(autouse=True)
def saldos_limpios():
    reiniciar_saldos()
    yield
    reiniciar_saldos()
