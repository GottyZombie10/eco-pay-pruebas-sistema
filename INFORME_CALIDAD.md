# Informe de calidad y defectos - ECO-Pay

## Objetivo

Comprobar que ECO-Pay procese los pagos válidos y rechace los datos incorrectos
sin cambiar los saldos. También se revisó el tiempo de respuesta y el manejo
de entradas maliciosas. La base de datos del ejercicio es un diccionario en memoria.

## Ejecución de las pruebas

- Fecha de ejecución (Ecuador, UTC-5): 2026-12-10T22:36:04-05:00.
- Python 3.12.16 en Windows.
- Las pruebas se ejecutaron con pytest mediante `python ejecutar_suite.py`.
- Resultado: **74 pruebas aprobadas, 0 fallos**.
- Evidencias: [salida completa](evidencias/ejecucion.txt), [JUnit XML](evidencias/resultados.xml), [resumen JSON](evidencias/resumen.json).

| Archivo | Casos | Resultado |
|---|---:|---|
| `test_funcional.py` | 5 | Aprobadas |
| `test_integracion.py` | 8 | Aprobadas |
| `test_rendimiento.py` | 1 | Aprobadas |
| `test_seguridad.py` | 28 | Aprobadas |
| `test_unitario.py` | 30 | Aprobadas |
| `test_verificacion.py` | 2 | Aprobadas |

## Rendimiento

Se ejecutaron 500 transferencias de $10, una después de otra.
Se alternaron las cuentas para no agotar el saldo. El tiempo medido incluye
la validación, la transferencia, el identificador y la comprobación de la respuesta.

- Tiempo total: **0.005460 s**.
- Promedio: **0.010921 ms por operación**.
- Objetivo del Colab: promedio inferior a **1,0 ms**. Resultado: **cumplido**.
- Identificadores distintos: 500; dinero conservado y saldos finales correctos.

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
