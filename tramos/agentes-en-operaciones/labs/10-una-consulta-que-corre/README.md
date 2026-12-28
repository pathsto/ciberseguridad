# Una consulta que corre puede contestar otra pregunta

Caso ficticio. En las Termas del Tatú Azul, un agente escribe consultas SQL sobre los ingresos a los equipos. Acá está el programa que las corre, para completar, con una base chica y ocho consultas para revisar. **No hay ningún modelo:** lo reemplaza un fake model, una función con respuestas ya escritas. Ningún programa se conecta con nadie. La dirección 203.0.113.24 es de un rango reservado para ejemplos.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más: SQLite viene con Python. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `consultar.py` | El programa que completás: `autorizar`, `abrir`, `consultar` y `frase` |
| `cuentas.txt` | Lo que contaste a mano para cada pregunta |
| `prediccion.txt` | Si cada consulta contesta su pregunta: `bien` o `mal` |
| `corregidas.py` | Tus correcciones a las consultas del agente |
| `correr.py` | Corre los intentos y las consultas con tu programa. Sin nada al lado, explica las opciones |
| `revisar.py` y `check.sh` | Prueban lo tuyo, también con otros datos. Con `3`, `4` o `5` al lado, solo esa parte. `revisar.py` tiene adentro las respuestas: correlo, y leelo al final |
| `fake_model.py` | Los ocho pedidos, con su SQL |
| `datos.json`, `fuentes.json` | Las filas de la base y los períodos en que cada equipo mandó todos sus registros |
| `comun.py` | Arma la base y dice si una fuente está completa. No hace falta cambiarlo |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

La base se arma de nuevo en una carpeta temporal cada vez que corrés algo. Un intento de borrar no rompe nada tuyo.

## Qué tienen que hacer tus funciones

- **`autorizar`:** deja leer `ingresos` y `equipos`, y usar funciones como `count`. Todo lo demás se rechaza con `SQLITE_DENY`, también una tabla que se agregue mañana.
- **`abrir`:** devuelve la conexión, en modo de solo lectura y con `autorizar` registrada.
- **`consultar`:** devuelve la respuesta con sus cinco campos. `final` es `con_filas`, `sin_filas_completa`, `sin_filas_con_huecos` o `error`. `filas` tiene como mucho las del tope. `cortado` es `True` solo si había más que el tope. `completa` ya viene resuelto. `motivo` lleva el mensaje, si hubo un error.
- **`frase`:** un texto en el idioma que quieras. Lleva `busca`, `fuente`, cada equipo, `desde` y `hasta`, copiados como vienen en el pedido, y la cantidad de filas en cifras, también el 0. Cambia si el resultado se cortó. Cambia si `completa` es `False`, haya filas o no. Con un error, lleva el motivo y no una cantidad: no se contó nada.

## Qué tiene que cumplir una corrección

- Devuelve **una fila por cada cosa que se pide**, con su `id` en una columna; en C-6, la cuenta. Por eso no se usa `count(*)`: siempre devuelve una fila, también cuando no hay nada.
- El período va en `desde` y `hasta`, en UTC y con la forma `2026-12-18T21:00:00Z`. `desde` entra y `hasta` no. El SQL los usa como `:desde` y `:hasta`: así la frase no puede decir un período y la consulta mirar otro.
- Sirve cualquier SQL que dé las filas correctas, con estos datos y con otros.
- En C-8, agrandar el `LIMIT` no es una corrección: si hay más filas que ese número, vuelve a cortar sin avisar. El corte lo hace el programa, con su tope.

`prediccion.txt` acepta también `right` y `wrong`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Antes de correr, completá...»**: falta un renglón en ese archivo, no se entiende o no lo guardaste.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida, o una comilla o una llave sin cerrar en `corregidas.py`.
- **`unable to open database file`**: revisá que la dirección termine en `?mode=ro` y que esté `uri=True`.
- **`not authorized` en una consulta que tendría que pasar**: `autorizar` rechaza de más. Hace falta dejar pasar `SQLITE_SELECT`, `SQLITE_READ` y `SQLITE_FUNCTION`.
- **`no such column`**: un nombre mal escrito en tu SQL.
- **Una consulta que empieza con `WITH` da `not authorized`**: puede pasar si después solo contás sus filas, porque SQLite pregunta por ese nombre como si fuera otra tabla. Escribila con una subconsulta.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las salidas y el SQL con los de la práctica. También prueba `revisar.py` con otras versiones correctas y con versiones que tienen un error. Lee `clases/10-una-consulta-que-corre`. Corre con un usuario común y sin red.
