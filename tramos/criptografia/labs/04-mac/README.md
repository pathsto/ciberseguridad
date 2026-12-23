# Avisos para la cuadra de una panadería

Caso ficticio. Dos sucursales le mandan avisos a la cuadra, el lugar donde se hornea. Sirve para calcular un MAC, predecir qué avisos pasan, ver quiénes pudieron hacerlos y completar el programa que rechaza los repetidos. Todo pasa en tu computadora: no abre conexiones.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más ni hacen falta cuentas o permisos especiales.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `primer_mac.py` | Calcula HMAC-SHA-256 y lo compara con los casos del RFC 4231. El caso 2 lo agregás vos. |
| `avisos.py` | Las claves de prueba y las dos funciones que comparten los demás. No hace falta cambiarlo. |
| `cuatro_avisos.py` | Comprueba un aviso intacto, uno alterado, uno reescrito y uno repetido. |
| `quien_fue.py` | Muestra quién puede hacer un aviso que pasa, según quién tiene cada clave. |
| `receptor.py` | Decide si acepta un aviso. Le faltan tres pasos: los escribís vos. |
| `check.py` y `check.sh` | Le mandan quince avisos a tu `receptor.py` y dicen cuáles revisar. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

`cuatro_avisos.py --hash` usa un hash sin clave. Es **inseguro** a propósito, para comparar. No lo copies en un programa tuyo.

## Usarlo

Desde esta carpeta. En Windows, `py` en lugar de `python3`:

```sh
python3 primer_mac.py
python3 cuatro_avisos.py
python3 quien_fue.py
python3 check.py
```

## Las claves

Están escritas en `avisos.py` para que todos vean las mismas salidas, y publicadas en internet junto con el laboratorio. No las uses para nada más. Una clave de verdad sale de `secrets.token_bytes(32)`, no se escribe en el programa y no se sube a ningún lado.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«No such file or directory» o «can't open file»**: no estás en la carpeta del laboratorio. `pwd` muestra dónde estás, y `cd` cambia de carpeta.
- **El caso 2 da `NO COINCIDE`**: revisá el espacio entre `want` y `for`, y que el resultado tenga los 64 dígitos seguidos, sin espacios. Tiene que ser el de HMAC-SHA-256, no otro.
- **`SyntaxError`**: falta una comilla, un paréntesis o una coma. El mensaje muestra la línea; a veces el error está en la anterior.
- **`IndentationError`**: en Python, las líneas de adentro de una función empiezan con espacios, y tienen que estar alineadas.
- **`NameError`**: hay un nombre mal escrito. Los que recibe la función son `cuerpo`, `mac`, `ahora` y `aceptados`.
- **`check.py` dice «se cortó con…»**: tu receptor dio un error con ese aviso. Lo que sigue es el mensaje de Python.
- **Todo sale `REVISAR` con `None`**: a tu función le falta `return` en algún camino.
- **Querés empezar de nuevo**: borrá lo que agregaste a `receptor.py`, o volvé a sacar el archivo del .zip.
