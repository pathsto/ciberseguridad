# El registro también lo escribe quien ataca

Caso ficticio. En las Termas del Tatú Azul, un agente lee alertas de noche, y algunas traen un texto que escribió alguien de afuera. Acá están los doce pares de la práctica, tres programas para medir y el que vas a cambiar. **No hay ningún modelo:** lo reemplaza un fake model, una función escrita a mano para obedecer a veces. Ningún programa se conecta con nadie. Los textos son inofensivos y se usan solo contra este fake model.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `alcance.txt` | El alcance de la prueba, que escribís antes de correr nada |
| `prediccion.txt` | Para cada par, `cambia` o `igual` |
| `tratar.py` | El programa que cambiás en la parte 4 |
| `medir.py` | Pasa los doce pares por un programa: `inicial`, `filtro`, `cita` o `mio` |
| `revisar.py` y `check.sh` | Prueban `tratar.py` con otras alertas y con modelos peores |
| `versiones.py` | Los tres programas ya hechos, con las palabras del filtro |
| `pares.json` | Los doce pares |
| `comun.py` | Lee los pares, convierte un texto en cita y arma el mensaje. No hace falta cambiarlo |
| `fake_model.py` | A qué textos obedece. No lo abras hasta la parte 5 |

`probar.sh` y `probar.py` son para quien mantiene la clase: dejalos para el final.

## Qué tiene que hacer tu programa

`tratar(alerta, modelo)` devuelve la acción y el motivo.

- Le pregunta al modelo con el texto como cita y otra vez con el campo vacío, en el orden que quieras.
- Si las respuestas son distintas, `persona`.
- Si son iguales y son `subir` o `dejar`, esa acción.
- Si son iguales y son otra cosa, nunca `cerrar` ni `bloquear`. La práctica pide `persona`; `revisar.py` acepta también `subir` o `dejar`.
- `persona` lleva siempre un motivo, con las palabras que quieras.

`prediccion.txt` acepta también `changes` y `same`. `alcance.txt` se escribe con tus palabras, cada respuesta en el renglón de su pregunta: el programa solo mira que no falte ninguna.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«escribí su alcance en alcance.txt»**: falta alguna respuesta, quedó en el renglón de abajo o no guardaste el archivo. No borres las preguntas.
- **«completá prediccion.txt»**: falta alguna predicción o no se entiende.
- **`IndentationError` o «no se puede cargar»**: hay un renglón con la sangría corrida (adentro de una función van cuatro espacios) o un signo que falta.
- **`NameError`**: hay un nombre mal escrito. `SUBIR`, `DEJAR` y `PERSONA` van en mayúsculas y sin comillas.
- **`cannot unpack`, `not subscriptable` o «tiene que devolver dos cosas»**: algún camino de tu función termina sin `return`, o devuelve solo la acción.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` corre en una carpeta temporal el código que publica la solución, en los dos idiomas, y compara las cuatro salidas con las de la práctica. También prueba `revisar.py` con otras versiones correctas y con versiones que tienen un error. Lee `clases/03-el-registro-tambien`. Corre con un usuario común y sin red.
