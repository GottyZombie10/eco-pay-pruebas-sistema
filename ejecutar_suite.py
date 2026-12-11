"""Ejecuta la suite y produce evidencias y reporte sin inventar resultados."""
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
from datetime import datetime, timezone, timedelta
from xml.etree import ElementTree


def main():
    raiz = Path(__file__).resolve().parent
    evidencias = raiz / "evidencias"
    evidencias.mkdir(exist_ok=True)
    entorno = dict(os.environ, PYTHONIOENCODING="utf-8")
    proceso = subprocess.run(
        [sys.executable, "-m", "pytest", "-v", "-s", "--color=no",
         "--junitxml=evidencias/resultados.xml"],
        cwd=raiz, capture_output=True, text=True, encoding="utf-8", env=entorno)
    salida = proceso.stdout + proceso.stderr
    # Mantener las evidencias públicas sin rutas locales del equipo.
    salida = salida.replace(str(raiz), "<proyecto>").replace(str(Path(sys.executable)), "python")
    (evidencias / "ejecucion.txt").write_text(salida, encoding="utf-8")
    print(salida)
    if proceso.returncode:
        return proceso.returncode
    arbol = ElementTree.parse(evidencias / "resultados.xml")
    raiz_xml = arbol.getroot()
    for suite in raiz_xml.iter("testsuite"):
        suite.attrib.pop("hostname", None)
    arbol.write(evidencias / "resultados.xml", encoding="utf-8", xml_declaration=True)
    casos = list(raiz_xml.iter("testcase"))
    categorias = {}
    for caso in casos:
        nombre = caso.attrib["classname"]
        categorias[nombre] = categorias.get(nombre, 0) + 1
    carga = json.loads(re.search(r"CARGA_RESULTADO=(\{[^\n]+\})", salida).group(1))
    fecha = datetime.now(timezone(timedelta(hours=-5))).isoformat(timespec="seconds")
    resumen = {"fecha_ecuador": fecha, "python": platform.python_version(),
               "sistema": platform.system(), "pruebas": len(casos), "fallos": 0,
               "categorias": categorias, "rendimiento": carga}
    (evidencias / "resumen.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8")
    filas = "\n".join(f"| `{nombre}.py` | {cantidad} | Aprobadas |" for nombre, cantidad in sorted(categorias.items()))
    reporte = f'''# Informe de calidad y defectos - ECO-Pay

## Objetivo

Comprobar que ECO-Pay procese los pagos válidos y rechace los datos incorrectos
sin cambiar los saldos. También se revisó el tiempo de respuesta y el manejo
de entradas maliciosas. La base de datos del ejercicio es un diccionario en memoria.

## Ejecución de las pruebas

- Fecha de ejecución (Ecuador, UTC-5): {fecha}.
- Python {platform.python_version()} en {platform.system()}.
- Las pruebas se ejecutaron con pytest mediante `python ejecutar_suite.py`.
- Resultado: **{len(casos)} pruebas aprobadas, 0 fallos**.
- Evidencias: [salida completa](evidencias/ejecucion.txt), [JUnit XML](evidencias/resultados.xml), [resumen JSON](evidencias/resumen.json).

| Archivo | Casos | Resultado |
|---|---:|---|
{filas}

## Rendimiento

Se ejecutaron {carga['transacciones']} transferencias de $10, una después de otra.
Se alternaron las cuentas para no agotar el saldo. El tiempo medido incluye
la validación, la transferencia, el identificador y la comprobación de la respuesta.

- Tiempo total: **{carga['tiempo_total_s']:.6f} s**.
- Promedio: **{carga['promedio_ms']:.6f} ms por operación**.
- Objetivo del Colab: promedio inferior a **1,0 ms**. Resultado: **cumplido**.
- Identificadores distintos: {carga['ids_unicos']}; dinero conservado y saldos finales correctos.

Este tiempo corresponde a la ejecución local. Puede cambiar en otro equipo o si se agrega una conexión a una base de datos externa.

## Problemas encontrados y correcciones

Al probar las funciones originales del Colab se encontraron los siguientes problemas.
La tabla muestra qué pasaba y qué prueba revisa la corrección.

| ID | Severidad | Caso probado | Qué pasaba | Corrección y prueba |
|---|---|---|---|---|
| DEF-01 | Alta | Pago con `float("nan")` y código válido | Lanza un ValueError de conversión tardía, sin validar explícitamente el monto no finito | Rechazo temprano y mensaje de monto; `test_monto_invalido` |
| DEF-02 | Media | Cuenta formada por tres espacios | Pago aprobado | Formato de cuenta estricto; `test_cuentas_invalidas` |
| DEF-03 | Media | Dos pagos idénticos | Mismo identificador de transacción | UUID por pago; `test_identificadores_distintos` |
| DEF-04 | Alta | `debitar_saldo("CTA-001", -10)` | El saldo sube de 500 a 510 | Validación en base de datos; `test_base_datos_rechaza_debito_negativo` |
| DEF-05 | Alta | `procesar_pago(600, "CTA-001", codigo)` con saldo de 500 | Devuelve APROBADO sin consultar ni modificar el saldo | Transferencia integrada antes de aprobar; `test_rechazo_no_modifica_saldos` |

Los cinco casos se corrigieron y tienen pruebas para revisar que el problema
no vuelva a aparecer. También se usó `Decimal` para los montos y se reiniciaron
los saldos entre pruebas para que sus resultados no dependan del orden.

## Seguridad

Se usó la opción de probar entradas maliciosas que permite la guía.
`test_seguridad.py` prueba 7 entradas en 4 campos, para un total de **28 casos**.
Entre ellas hay texto parecido a inyección SQL, etiquetas de script, rutas,
código Python, un salto de línea y una cadena larga.

En todos los casos se comprueba que el programa lance `ValueError` y que los
saldos sigan iguales. El texto recibido no se ejecuta como código.

No se utilizó Bandit. Estas pruebas revisan las entradas del programa, no la
seguridad de un servidor. El código `CODIGO_ECO2026` es el ejemplo público del
taller y no sería suficiente para proteger pagos reales.

## Conclusión

Todas las pruebas de esta ejecución pasaron. Los pagos válidos actualizan ambas
cuentas y los pagos rechazados dejan los saldos iguales. La carga de 500 operaciones
también cumplió el límite de tiempo del Colab. Estos resultados corresponden a
los casos probados en la simulación; no significan que se hayan cubierto todos
los errores posibles.
'''
    (raiz / "INFORME_CALIDAD.md").write_text(reporte, encoding="utf-8")
    print(f"Informe generado: {len(casos)} pruebas aprobadas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
