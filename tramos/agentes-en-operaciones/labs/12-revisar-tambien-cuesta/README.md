# Revisar también cuesta: cuántas alertas entran en un turno

Caso ficticio. En las Termas del Tatú Azul, Elsa Barrios tiene 480 minutos por turno para alertas. Un agente le deja una propuesta para cada una: hay que revisarlas todas y rehacer una de cada cinco. Vas a calcular cuántas entran, hasta dónde aguanta y qué hacer el día en que llegan 300. **No hay ningún modelo:** un programa arma las alertas, siempre las mismas, y los minutos y los precios son inventados. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `cuentas.py` | Las tres cuentas y la regla que completás |
| `revisar.py` y `check.sh` | Prueban lo que escribiste con números de otro lugar inventado |
| `correr.py` | Pasa los días del caso por tus cuentas |
| `comun.py` | Los números del caso y las alertas. No hace falta cambiarlo. Leerlo antes de la parte 5 te cuenta qué alertas eran un problema |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tiene que hacer cada función

- **`por_alerta(revisar, a_mano, cada)`** devuelve los minutos que lleva cada alerta con el agente: revisarla, más la parte que toca por rehacer una de cada `cada`.
- **`tope_revisar(turno, llegan, a_mano, cada)`** devuelve hasta cuántos minutos puede llevar revisar para que entren todas. Si da menos de cero, devolvelo así.
- **`no_cierran(dias)`** devuelve una lista con el número (`dia`) de cada día que no cierra, sin repetir y en cualquier orden. Si cierran todos, la lista vacía. Un día no cierra si:
  - `esperaban + entraron` no es igual a `atendidas + cerradas + quedan`, o
  - `esperaban` no es igual a `quedan` del día anterior de la lista. Al primero no se le pide esto.
- **`regla(alerta)`** devuelve un valor, y va primero la alerta que tiene el más chico. Puede ser un número, un texto o varios valores entre paréntesis, siempre de la misma forma. Si dos empatan, va primero la que llegó antes. Vale cualquier orden, si con la misma alerta da siempre lo mismo y no cambia con `texto`.

No redondees los minutos: se aceptan con dos decimales, y con menos no.

Cada alerta es un diccionario con `id`, `dia`, `hora`, `equipo`, `importancia`, `repetida`, `tipo` y `texto`. `importancia` va de 1 a 3, y 3 es la más alta. `repetida` es cuántas lleva ese equipo esa noche, contando esta.

## Qué muestra `correr.py`

| Pedido | Qué muestra |
| --- | --- |
| `python3 correr.py` | Un día común, a mano y con el agente, y los dos límites |
| `python3 correr.py cuenta 150 2` | Lo mismo con otras alertas por día y otros minutos de revisión |
| `python3 correr.py pico` | El día de 300 y las tres salidas |
| `python3 correr.py cola` | Dónde quedan los problemas del pico con tu regla |
| `python3 correr.py cola caja` | Lo mismo, si el ruido apunta a otro equipo: `bar`, `caja`, `consultas`, `contable`, `correo`, `lavadero`, `recepcion` o `spa` |
| `python3 correr.py tope` | El día del pico con tres topes de gasto |
| `python3 correr.py tope 600` | Lo mismo, con el tope que elijas |

Con `en` adelante, `python3 correr.py en pico`, sale en inglés.

El programa supone que todas las alertas llevan el promedio, que las 300 ya están cuando empieza el turno y que el agente propone en el orden de tu regla. En un día real nada de eso es tan parejo.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Falta escribir»** o **«no devolvió nada»**: la función no tiene su `return`, o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida. Adentro de una función van cuatro espacios, y cuatro más por cada `for` o `if`.
- **`KeyError`**: un nombre entre corchetes no existe. Van entre comillas y sin tilde.
- **`TypeError` con `None`** en `no_cierran`: el primer día no tiene día anterior. Preguntá antes `if anterior is not None`.
- **«los valores no se pueden comparar»**: la regla devuelve a veces un número y a veces un texto. Tiene que ser siempre la misma forma.
- **Aparece el modo de uso**: hay un nombre mal escrito o un número de más.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las salidas con las de la práctica. También prueba otras versiones correctas, versiones que tienen un error y las tres reglas de la solución. Lee `clases/12-revisar-tambien-cuesta`. Corre con un usuario común y sin red.
