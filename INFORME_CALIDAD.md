# Informe de calidad y defectos - ECO-Pay

## Objetivo y alcance

Validar el módulo de pagos del taller de Ingeniería de Software II de ECOTEC:
reglas de negocio, integración de saldos, flujo funcional, carga y entradas maliciosas.
Se ejecuta una simulación local en memoria, sin API HTTP, servidor ni base persistente.

## Entorno y evidencia

- Fecha de ejecución (Ecuador, UTC-5): 2026-12-10T22:26:35-05:00.
- Python 3.12.16 en Windows.
- Motor: pytest. Ejecución: `python ejecutar_suite.py`.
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

Se ejecutaron 500 transferencias secuenciales de USD 10, alternando
origen y destino sin reiniciar los saldos durante el ciclo. El cronómetro incluye
validación, transferencia, generación de identificador y comprobación de respuesta.

- Tiempo total: **0.008337 s**.
- Promedio: **0.016674 ms por operación**.
- Objetivo del Colab: promedio inferior a **1,0 ms**. Resultado: **cumplido**.
- Identificadores distintos: 500; dinero conservado y saldos finales correctos.

La medida corresponde a este equipo y ejecución; no es una garantía para red, concurrencia o producción.

## Defectos observados en el código base y correcciones

Los siguientes hallazgos se reprodujeron con las funciones originales del Colab docente.
Las pruebas del proyecto comprueban que no reaparezcan en la versión corregida.

| ID | Severidad | Reproducción en la base | Comportamiento observado | Corrección y regresión |
|---|---|---|---|---|
| DEF-01 | Alta | Pago con `float("nan")` y código válido | Lanza un ValueError de conversión tardía, sin validar explícitamente el monto no finito | Rechazo temprano y mensaje de monto; `test_monto_invalido` |
| DEF-02 | Media | Cuenta formada por tres espacios | Pago aprobado | Formato de cuenta estricto; `test_cuentas_invalidas` |
| DEF-03 | Media | Dos pagos idénticos | Mismo identificador de transacción | UUID por pago; `test_identificadores_distintos` |
| DEF-04 | Alta | `debitar_saldo("CTA-001", -10)` | El saldo sube de 500 a 510 | Validación en base de datos; `test_base_datos_rechaza_debito_negativo` |
| DEF-05 | Alta | `procesar_pago(600, "CTA-001", codigo)` con saldo de 500 | Devuelve APROBADO sin consultar ni modificar el saldo | Transferencia integrada antes de aprobar; `test_rechazo_no_modifica_saldos` |

Estado de los cinco hallazgos: **corregidos y cubiertos por pruebas de regresión**.
Además se usa `Decimal` para dinero y se restablecen los saldos antes y después
de cada prueba, evitando contaminación entre ejecuciones.

## Seguridad

Se eligió la alternativa de validación dinámica de entradas permitida en el PDF.
`test_seguridad.py` verifica 7 entradas maliciosas en 4 campos: **28 casos**.
Incluye patrones de inyección SQL, etiquetas de script, rutas, texto con apariencia
de código Python, salto de línea y cadena extensa. Cada caso debe lanzar ValueError
y conservar todos los saldos. Se rechazan entradas inválidas, sin ejecutarlas ni
alterarlas para intentar aceptarlas. No se usa `eval`, SQL ni comandos con datos del usuario.

No se ejecutó Bandit: no se atribuyen resultados de análisis estático a estas pruebas.
El código público `CODIGO_ECO2026` se conserva por compatibilidad conceptual con el
taller: **no constituye autenticación real**. Tampoco se evalúan autorización,
cifrado, persistencia o ataques a servicios externos.

## Conclusión

La versión evaluada cumple los casos definidos: pagos válidos, rechazos sin cambios
de saldo, flujo completo, 500 operaciones bajo el objetivo docente y rechazo de
entradas maliciosas. No quedan fallos abiertos en la suite ejecutada; esto no demuestra
ausencia de todo defecto posible. El alcance es una simulación académica local.
