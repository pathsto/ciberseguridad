# Un traslado que se puede cortar

Caso ficticio. Un taller que restaura calesitas tiene dos sedes, el galpón y la plaza, y anota en una base de datos cuántas gubias hay en cada una. Con este laboratorio cortás un traslado por la mitad, mirás qué quedó y corregís el programa. Todo pasa en archivos de tu máquina: no usa la red.

Necesitás Python 3.8 o posterior y una consola de SQLite. No hacen falta permisos especiales ni cuentas.

## La consola

Sirve cualquiera de estas dos:

- **`sqlite3`**. Fijate si ya está con `sqlite3 --version`. En Debian y Ubuntu se instala con `sudo apt install sqlite3`; macOS la trae. Para Windows, está en la [página de descargas de SQLite](https://www.sqlite.org/download.html), entre las herramientas de línea de comandos.
- **`python3 -m sqlite3`**, si tu Python es 3.12 o posterior. No hay que instalar nada más.

La forma de mostrar los resultados cambia: `galpon|20` en `sqlite3`, `('galpon', 20)` en la de Python y una tabla con bordes en las versiones más nuevas de `sqlite3`. También cambia el comienzo de los mensajes de error. Los datos son los mismos.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `taller.py` | Prepara la base, la muestra y revisa tu programa. |
| `mover.py` | El programa que mueve gubias. Se copia a `trabajo/`, y ahí lo cambiás. |
| `check.sh` | Prueba tu programa y dice qué revisar. Es lo mismo que `python3 taller.py revisar`. |
| `registro.sql` | El archivo de la parte 5. |
| `crear.sql`, `crear-caso.sql` | Las tablas y los datos del comienzo. |

`probar.sh` y `solucion.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 taller.py nueva
python3 taller.py ver
python3 trabajo/mover.py galpon plaza 4
python3 taller.py ver
bash check.sh
```

`nueva` vuelve la base al comienzo y no toca tu `trabajo/mover.py`. Para empezar también con el programa original, borrá tu copia y corré `nueva` otra vez. Para `galpon`, `plaza` y las demás palabras no uses acentos ni mayúsculas.

## Si algo falla

- **`no such table: sedes`**: la consola o el programa abrieron una base vacía. Revisá que estés en esta carpeta y corré `python3 taller.py nueva`.
- **`database is locked`**: otra ventana tiene una transacción abierta. Buscala y cerrala con `ROLLBACK;` o `.quit`.
- **`nueva` no puede borrar la base**: cerrá la consola que la tiene abierta.
- **`attempt to write a readonly database`**: corriste `nueva` con la consola abierta, y quedó unida a la base anterior. Salí con `.quit` y volvé a abrirla.
- **La consola muestra `...>` o `...` y espera**: a la instrucción le falta el punto y coma. Escribilo y apretá Enter.
- **`IndexError: list index out of range`**: a `mover.py` le faltan datos. Van tres: desde, hacia y cuántas.
- **Un archivo `gubias.db-journal`**: es de SQLite, para volver atrás. No lo borres.
- **`check.sh` muestra un `Traceback`**: tu programa se detuvo con un error de Python. La última línea dice cuál.

## Mantenimiento

`bash probar.sh` hace todas las partes de la práctica con las dos consolas, comprueba que el programa dado y el que solo tiene `BEGIN` y `COMMIT` no pasen, y que sí pasen dos soluciones distintas. Usa una carpeta temporal. Necesita `sqlite3`, y prueba también la consola de Python si es 3.12 o posterior.

Para cortar en cada punto, `revisar` corre el programa con las instrucciones a la vista, por medio de `set_trace_callback`, y cierra el proceso con `os._exit` justo antes de cada una.
