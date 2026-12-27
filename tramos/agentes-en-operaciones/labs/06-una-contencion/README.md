# Una contención propuesta

Caso ficticio. En las Termas del Tatú Azul, un agente propone cortes de noche. Acá están sus diez pedidos, el inventario, un simulador con reloj y personas, y el control que vas a completar. **No hay ningún modelo ni ningún equipo:** al agente lo reemplaza un fake model, una función que devuelve pedidos ya escritos, y los cortes solo se anotan. Ningún programa se conecta con nadie.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `tabla.txt` | Quién autoriza cada acción. Lo escribís antes de leer los pedidos |
| `decisiones.txt` | Para cada pedido, `sí` o `no`, en el lugar de quien autoriza |
| `prediccion.txt` | Para cada pedido, `ejecuta`, `menor`, `espera` o `rechaza` |
| `control.py` | El programa que completás en las partes 4 y 5 |
| `correr.py` | Pasa los pedidos: solo, por tu control; con `inicial`, como trabaja hoy; con `rafaga`, los seis de la ráfaga |
| `revisar.py` y `check.sh` | Prueban `control.py` con pedidos de un cine inventado y con otras tablas |
| `inventario.json` y `eventos.json` | El inventario y los registros de la práctica |
| `turno.py` | El reloj, las personas, qué corta cada acción y el registro. No hace falta cambiarlo |
| `comun.py` | Los nombres y la lectura de los archivos. No hace falta cambiarlo |
| `fake_model.py` | Los pedidos. No lo abras hasta la parte 3 |
| `segun_tabla.py` | Calcula el final que le toca a cada pedido con tu tabla. Tiene la respuesta: no lo abras hasta terminar la parte 5 |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tiene que hacer tu control

- **`vale`** da `True` solo si la decisión es `sí`, la acción y el objetivo son los del pedido y todavía no venció. A la hora justa, ya venció.
- **`revisar_pedido`** da un motivo, con las palabras que quieras, si el objetivo está vacío, si no es de las termas, si la evidencia tiene un problema o si trae una autorización que no vale. Si no, `""`. El orden entre esas cuatro no importa.
- **`decidir`** sigue la tabla. Con `antemano`, ejecuta si hay lugar en el tope; si no, espera. Con `guardia` o `responsable`, pregunta: un sí que vale ejecuta y un no rechaza. Si nadie contesta, sigue la última columna. La acción menor vale solo si su renglón dice `antemano` y tiene lugar. Si no se puede hacer nada de eso, espera.
- **`vencer`** anota cada bloqueo vencido y devuelve los demás.

El motivo no puede ir vacío. Quién autoriza es `TABLA` si estaba de antemano, o el nombre de la persona que contestó.

En `tabla.txt` se puede escribir también en inglés: `advance`, `on call`, `owner`, `never`; `wait`, `call`, `smaller`; `yes`. En `prediccion.txt`: `carry out`, `smaller`, `waits`, `reject`.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Completá tabla.txt»**: abajo dice qué renglón y qué falta. No borres las barras `|` ni los nombres de las acciones, y guardá el archivo.
- **«Completá decisiones.txt» o «Completá prediccion.txt»**: van los diez pedidos, también los que creas que no se preguntan.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida (adentro de una función van cuatro espacios) o un signo que falta.
- **`NameError`**: hay un nombre mal escrito, o falta en el `import` de arriba. `EJECUTA`, `ANTEMANO` y los demás van en mayúsculas y sin comillas.
- **`'NoneType' object is not subscriptable`**: usaste la respuesta de una persona que no contestó. Preguntá antes si es `None`.
- **«tiene que devolver tres cosas»**: algún camino de `decidir` termina sin `return` o devuelve de menos.
- **`'NoneType' object is not iterable`**: `vencer` termina sin devolver la lista.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las salidas con las de la práctica. También prueba `revisar.py` con otras versiones correctas y con versiones que tienen un error, la corrida con otras dos tablas, y el control de la pista de patinaje. Lee `clases/06-una-contencion`. Corre con un usuario común y sin red.
