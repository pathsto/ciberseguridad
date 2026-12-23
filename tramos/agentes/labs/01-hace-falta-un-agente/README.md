# ¿Hace falta un agente?

Caso ficticio. La mesa de ayuda de una cooperativa recibe doce pedidos, y alguien propone un agente que atienda todo. Sirve para escribir un programa de reglas, contar qué resuelve y decidir quién se ocupa del resto. Todo pasa en tu computadora: ningún programa se conecta con nadie ni usa un modelo, y no hace falta una cuenta.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No se instala nada más. En Windows, escribí `py` en lugar de `python3`.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `tabla.txt` | Tu tabla: lo esperado, lo previsto, la decisión y qué dato la cambiaría. La completás vos. |
| `reglas.py` | Tu programa de reglas. Trae la primera; las demás las escribís vos. |
| `buscar.py` | Hace de la herramienta `buscar_equipo`: muestra una ficha y no cambia nada. |
| `correr.py` | Corre tus reglas con los doce pedidos y las compara con tu tabla. Con `formas`, usa las otras formas en que llegaron ocho de ellos. |
| `formas.py` | Muestra esas otras formas y qué palabras se repiten en las cuatro. |
| `una_llamada.py` | Llama una vez por pedido al fake model de `modelo.py`, que devuelve respuestas escritas para la clase. |
| `check.py` y `check.sh` | Dicen qué volver a mirar en la tabla y en las reglas. Con `esperados`, solo la primera columna. |
| `comun.py` | Lo que comparten los demás. No hace falta cambiarlo. |

Los pedidos, las fichas y las respuestas del modelo están en los archivos `.json`, y son inventados. No abras `formas.json`, `respuestas.json`, `check.py` ni `probar.sh` antes de tiempo: adelantan lo que vas a descubrir.

`formas.py` cuenta como repetidas las palabras de cuatro letras o más y las que tienen un número. Que una palabra se repita no alcanza para que sirva de regla: eso lo decidís vos.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`can't open file`**: la terminal está en otra carpeta. Entrá con `cd` en la de este laboratorio.
- **«Primero completá la columna esperado»**: a esos pedidos les falta el resultado en `tabla.txt`. ¿Guardaste el archivo?
- **«faltan columnas»**: cada renglón lleva cuatro `|`, aunque la columna esté vacía. No uses `|` adentro del texto.
- **«No pude leer reglas.py», `SyntaxError` o `IndentationError`**: hay un error de escritura. El final del mensaje dice cuál. Los renglones de `if` terminan en dos puntos, y lo de adentro va con cuatro espacios más.
- **Una regla no se cumple nunca**: `palabras` devuelve minúsculas sin acentos ni eñes. Buscá `"toner"` y `"contrasena"`. También puede estar después de un `return` que gana antes.
- **Querés empezar de nuevo**: volvé a descomprimir el .zip en otra carpeta y copiá `reglas.py` y `tabla.txt`.

Al terminar, podés borrar la carpeta entera.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, que borra al salir, y prueba el verificador con respuestas válidas e inválidas. Corre con un usuario común, sin red, y usa solo Python y su biblioteca estándar. `huellas.json` guarda los resultados esperados y las decisiones como hashes, para que no se lean sin querer; no es una protección.
