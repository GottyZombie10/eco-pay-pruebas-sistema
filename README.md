# ECO-Pay - Taller 015

Ingeniería de Software II (COM345), Universidad ECOTEC.

Este programa simula un pago entre dos cuentas. Revisa los datos y el saldo antes
de hacer la transferencia. El trabajo parte del
[código de Colab de la guía](https://colab.research.google.com/drive/15lnU90d4ywcpaonPIfbPW-c8oSKN8VK2?usp=sharing).

## Notebook

El taller está en [ECO_Pay_Taller.ipynb](ECO_Pay_Taller.ipynb), con las cuatro
actividades, las pruebas ejecutadas y las tres preguntas respondidas al final.

Para volver a ejecutarlo en Colab:

1. Ir a **Archivo → Abrir notebook → GitHub** y pegar el enlace de este repositorio.
2. Seleccionar `ECO_Pay_Taller.ipynb`.
3. Elegir **Entorno de ejecución → Ejecutar todas**.

El notebook crea los archivos en la carpeta `eco_pay_taller`.

## Ejecutar desde Python

Con Python 3.10 o superior, abrir una terminal en la carpeta del proyecto:

```bash
python -m pip install -r requirements.txt
python ejecutar_suite.py
```

El segundo comando ejecuta todas las pruebas y guarda el informe y los resultados.
Para probar un pago por teclado se puede usar `python interfaz.py`.

Ejemplo: monto `50.00`, origen `CTA-001`, destino `CTA-002` y código `CODIGO_ECO2026`.
El origen empieza con $500 y el destino con $50. Después del pago quedan con $450
y $100, respectivamente.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `eco_pay.py` | Procesa el pago y devuelve la respuesta. |
| `validaciones.py` | Revisa el monto y el formato de las cuentas. |
| `base_datos.py` | Guarda los saldos en un diccionario y realiza la transferencia. |
| `interfaz.py` | Recibe los datos y muestra si el pago fue aprobado o rechazado. |
| `test_*.py` | Pruebas unitarias, de integración, funcionales, rendimiento y seguridad. |
| `conftest.py` | Reinicia los saldos para que las pruebas no dependan unas de otras. |
| `ejecutar_suite.py` | Ejecuta las pruebas y genera el informe. |

## Cambios al ejemplo de la guía

El PDF pide una cuenta de destino, pero el Colab usa ese argumento para el código
de validación. Por eso la llamada quedó así:

```python
procesar_pago(50, "CTA-001", "CTA-002", codigo_validacion="CODIGO_ECO2026")
```

Se mantuvo el código del taller y el límite de $10.000. También se agregó la
comprobación del saldo antes de aprobar el pago. Los montos usan `Decimal` para
evitar errores de precisión y cada transacción recibe un UUID.

Las cuentas deben existir y tener formato `CTA-001` o `CTA-001-TEST`. Los montos
permitidos van de $0,01 a $10.000, con hasta dos decimales.

## Resultados

La suite tiene **74 pruebas**. Los resultados de la ejecución están en el
[informe de calidad](INFORME_CALIDAD.md) y en la carpeta [evidencias](evidencias/).
La prueba de rendimiento hace 500 transferencias y compara el promedio con el
límite de 1 ms del Colab.

Para seguridad se usaron pruebas de entradas maliciosas, una de las opciones del
PDF. El programa es una simulación: los saldos se guardan en memoria y el código
de verificación es el valor público del taller.

## Defensa oral

1. **¿Por qué es necesario aislar las pruebas unitarias de las de integración?**

   Porque revisan cosas diferentes. Las unitarias prueban la función de pago
   usando un reemplazo de la base de datos, llamado mock. Las de integración
   comprueban que el pago y la base de datos funcionen juntos. Separarlas ayuda
   a encontrar dónde está el error. Además, cada prueba empieza con los mismos
   saldos para que una no afecte a la siguiente.

2. **¿Qué indica si el promedio supera 1 ms por transacción?**

   Que no se cumplió el tiempo esperado en el ejercicio. Habría que revisar el
   código y repetir la medición, porque también influye la carga del equipo.
   Un pago puede dar el resultado correcto y aun así tardar más de lo esperado.

3. **¿Qué beneficio aporta subir los tests a GitHub?**

   Permite guardar las pruebas junto con el código y su historial de cambios.
   Así otra persona puede ejecutarlas y revisar los resultados. También sirven
   para comprobar que un cambio nuevo no dañe algo que antes funcionaba.
