# El pedido del agente: tres datos que cambian

El laboratorio de la clase 15 de Economía y organizaciones. Sortea tres datos del caso ficticio de la práctica (el precio del agente, sus horas de mantenimiento y la probabilidad de un incidente por mes) y revisa los totales que calculaste con ellos. Necesitás Python 3.8 o más nuevo. No hace falta `sudo`, conexión ni instalar nada. Todos los montos son inventados.

Hacé antes las partes 1 a 3 de la práctica: vas a usar la hoja corregida.

1. `python3 pedido.py sortear` muestra los tres datos y arma `trabajo/respuestas.txt`. Con un número al final, como `python3 pedido.py sortear 7`, repite siempre el mismo sorteo.
2. Abrí `trabajo/respuestas.txt` con un editor de texto. En cada caso escribí tu `prediccion` antes de calcular: `reglas` o `agente`.
3. Calculá en tu hoja y completá `reglas` y `agente`, los totales a 24 meses, y `gana`, la opción que cuesta menos.
4. `python3 pedido.py revisar` los revisa. También sirve `sh check.sh`.

No leas `pedido.py` ni `probar.py` antes de terminar: adentro están las cuentas.

Los totales se pueden escribir como `45840`, `45 840`, `45.840` o `45,840`, con decimales o sin ellos. Se acepta una diferencia de hasta 1 por redondeo. El agente se calcula con la mitad de la probabilidad, como en la hoja corregida. Que una predicción no coincida no cuenta como falla. El verificador no revisa las seis fallas del pedido ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) o usá en papel los datos que trae la práctica |
| `can't open file` | La terminal está en otra carpeta. Entrá en `labs/15-repaso-integrador` con `cd` |
| `Ya hay un sorteo en trabajo/` | Seguí con ese, o mové la carpeta `trabajo` a otro lugar y sorteá de nuevo |
| `no es el total con ese dato` en un solo caso | Mirá si volviste a los valores originales antes de poner ese cambio |
| `no es el total con ese dato` en todos | Revisá la hoja corregida: con los datos originales tiene que dar 45 840 y 47 000 |
| `con los totales correctos gana la otra` | Mirá primero los totales de ese caso. Si están bien, gana la que cuesta menos |
| Solo falla `frecuencia.agente` y `todos.agente` | La probabilidad del agente es la mitad de la nueva: `=B5/2` en B10 |

Mantenimiento: `sh probar.sh` prueba el sorteo, comprueba que el verificador acepte respuestas correctas escritas de varias maneras y rechace las que no cumplen, y rehace las cuentas de la hoja publicada en la clase. `sh preparar.sh` es lo mismo que `sortear`.
