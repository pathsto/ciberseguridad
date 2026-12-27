# Cada afirmación, con su evidencia

Caso ficticio. En las Termas del Tatú Azul hubo ingresos raros con la cuenta `lavadero`, y un agente contestó qué pasó con catorce afirmaciones. Acá está el verificador para completar, con los datos para probarlo. **No hay ningún modelo:** lo reemplaza un fake model, una función con respuestas ya escritas. Ningún programa se conecta con nadie. La dirección 203.0.113.24 es de un rango reservado para ejemplos.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `verificador.py` | El programa que completás, en cuatro lugares |
| `prediccion.txt` | Lo que esperás para cada una de las catorce |
| `mias.json` | Tus propias afirmaciones, para la parte 5 |
| `revisar.py` y `check.sh` | Prueban tu verificador con afirmaciones de otro lugar inventado, válidas e inválidas |
| `correr.py` | Pasa las catorce por tu verificador. Con `mias.json`, pasa las tuyas |
| `fake_model.py` | Las catorce respuestas ya escritas |
| `eventos.json`, `respuestas.json`, `fuentes.json` | Los registros, lo que contestaron las herramientas y los tramos completos de cada fuente |
| `comun.py` | Lee los datos, repite una consulta y revisa la forma. No hace falta cambiarlo |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tiene que hacer el verificador

- **Hecho:** `comprobada` si lo citado existe, tiene ese campo y su valor es igual. Si no, `rechazada`.
- **Ausencia:** `comprobada` si la consulta da cero y, en cada equipo, un tramo completo cubre todo el período. `desde` entra en el período y `hasta` no. Si no, `rechazada`.
- **Deducción:** siempre `para revisar`.
- Todo rechazo lleva un motivo, con las palabras que quieras.
- El texto de un hecho lleva la cita, el campo y el valor guardado, y no cambia con lo que escribió el agente. Lo demás es libre.

`prediccion.txt` acepta también `checked`, `rejected` y `for review`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Antes de correr, completá prediccion.txt»**: falta alguna predicción, no se entiende o no guardaste el archivo.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida (adentro de una función van cuatro espacios) o, en un texto que empieza con `f"`, comillas dobles repetidas adentro de las llaves.
- **`KeyError`**: el programa pidió un campo que ese registro no tiene. Preguntá antes con `in`.
- **`cannot unpack` o «tiene que devolver dos cosas»**: algún camino de tu función termina sin `return`, o devuelve solo el estado.
- **«no es un JSON válido»**: en `mias.json` suele faltar una coma entre dos afirmaciones, o sobrar una después de la última.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara su salida con la de la práctica. También prueba el verificador con otras versiones correctas y con versiones que tienen un error. Lee `clases/02-cada-afirmacion`. Corre con un usuario común y sin red.
