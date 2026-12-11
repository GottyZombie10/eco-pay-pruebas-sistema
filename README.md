# ECO-Pay | Pruebas de sistema

Taller de Ingeniería de Software II (COM345), Universidad ECOTEC.
Entrega mediante **este repositorio de GitHub**, con notebook ejecutado, código y evidencias.

## Empezar por el notebook

Abrir **[ECO_Pay_Taller.ipynb](ECO_Pay_Taller.ipynb)**. Incluye las cuatro actividades,
código, salidas reales, informe y respuestas para la defensa oral.
En Colab: Archivo → Abrir notebook → GitHub → pegar la URL de este repositorio.
Después elegir Entorno de ejecución → Ejecutar todas. El notebook crea los módulos
en una subcarpeta `eco_pay_taller` y no necesita clonar el repositorio.

## Ejecutar localmente

Requiere Python 3.10 o superior. Desde la carpeta del proyecto:

```bash
python -m pip install -r requirements.txt
python ejecutar_suite.py
```

El comando ejecuta todas las pruebas y actualiza `evidencias/` e `INFORME_CALIDAD.md`.
Para ejecutar solamente los tests: `python -m pytest -v -s`.
Para probar la entrada de usuario: `python interfaz.py`.
Datos de ejemplo: monto `50.00`, origen `CTA-001`, destino `CTA-002`, código `CODIGO_ECO2026`.

## Correspondencia con la guía

| Actividad | Implementación |
|---|---|
| 1. Código y versiones | `eco_pay.py`, `base_datos.py`, `validaciones.py`, `.gitignore`, historial Git |
| 2. Unitarias e integración | `test_unitario.py`, `test_integracion.py`, aislamiento en `conftest.py` |
| 3. Funcionales y rendimiento | `interfaz.py`, `test_funcional.py`, `rendimiento.py`, `test_rendimiento.py` |
| 4. Seguridad y reporte | `test_verificacion.py`, `test_seguridad.py`, `INFORME_CALIDAD.md`, `evidencias/` |

## Cómo se adaptó el código docente

Fuente: [Colab proporcionado en la guía](https://colab.research.google.com/drive/15lnU90d4ywcpaonPIfbPW-c8oSKN8VK2?usp=sharing).
Se conserva la organización por actividades, pytest, código de verificación,
límite de 10000, cuentas de ejemplo, carga de 500 operaciones y objetivo de 1 ms.
El PDF pide una cuenta destino, mientras el Colab usa el tercer argumento para el código.
Para incluir ambas condiciones sin ambigüedad, la versión entregada usa:

```python
procesar_pago(50, "CTA-001", "CTA-002", codigo_validacion="CODIGO_ECO2026")
```

Las llamadas y pruebas del ejemplo se actualizaron a esta firma. Se mantiene la clave
`cuenta` de la respuesta original y se agregan destino y saldos. El rango monetario
es `0 < monto <= 10000`, con hasta dos decimales; se permite 0.01, coherente con la
condición del código base y la regla de monto positivo del PDF.

La función ahora consulta y actualiza ambos saldos antes de devolver APROBADO.
Se usa dinero decimal y UUID para los identificadores. Las cuentas válidas tienen
formato `CTA-001` o `CTA-001-TEST` y deben existir en la base simulada.

## Resultados y alcance

Consultar el [informe de calidad](INFORME_CALIDAD.md) y las [evidencias](evidencias/).
Las pruebas de seguridad usan la alternativa dinámica autorizada en la guía.
El umbral de rendimiento es el del Colab; puede variar según el equipo.
Es un ejercicio en memoria, sin servicio web ni procesamiento de dinero real.

## Defensa oral

1. **¿Por qué aislar pruebas unitarias e integración?** Las unitarias sustituyen la
   base de datos con un mock para comprobar reglas y respuestas de una función.
   Las de integración usan los módulos reales y comprueban cambios de saldo. Así
   podemos localizar si un fallo está en la lógica aislada o en la interacción.
   Reiniciar los saldos evita que una prueba dependa del orden de las anteriores.
2. **¿Qué indica superar 1 ms por transacción?** Incumple el objetivo del ejemplo
   en esa ejecución. Se debe revisar la lógica, el costo de validación y el estado
   del equipo, repetir bajo condiciones comparables y medir antes de optimizar.
   Por sí solo no prueba un defecto funcional ni predice el rendimiento en red.
3. **¿Qué aporta subir los tests a GitHub?** Conserva el historial junto al código,
   permite reproducir resultados, revisar cambios y detectar regresiones. También
   permite incorporar integración continua; publicar pruebas por sí solo no las
   ejecuta automáticamente.
