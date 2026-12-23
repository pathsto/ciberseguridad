# Buscar un token propio

Programas cortos en Python que fabrican un token de tres maneras y buscan de qué semilla salió. No abren conexiones, no usan cuentas y no necesitan permisos de administrador. Todos los tokens los fabricás vos y no abren nada.

Hace falta Python 3.8 o más nuevo, sin instalar ninguna biblioteca. En Windows el comando puede ser `py` en lugar de `python3`.

Desde la raíz de tu copia del camino:

```sh
cd tramos/criptografia/labs/02-tokens-que-no-se-adivinan
python3 --version
python3 preparar.py
```

`preparar.py` crea `trabajo/busqueda.py`, el único archivo que vas a cambiar. Tiene dos funciones para completar.

| Archivo | Para qué |
| --- | --- |
| `fabrica.py` | Las dos maneras de fabricar un token: con una semilla (insegura, solo para la demostración) y con `secrets` |
| `generar.py` | `python3 generar.py segundos`, `milisegundos` o `secrets`. Muestra un token y una hora aproximada |
| `buscar.py` | `python3 buscar.py segundos TOKEN DESDE HASTA`, o `milisegundos`. Usa tu función. `DESDE` y `HASTA` van siempre en segundos |
| `comprobar.py` | `python3 comprobar.py`. Prueba tus dos funciones con casos que cambian cada vez |

`comprobar.py` contesta:

- **`bien`** en las siete líneas: las dos funciones hacen lo que se pide. Sale con 0.
- **`MAL`**: dice qué se esperaba. Sale con 1. Hasta que completes `bits`, sus tres líneas dicen `MAL`.
- **«Falta trabajo/busqueda.py»**: corré `python3 preparar.py`. Sale con 2.

## Si algo falla

- **`No such file or directory` o `No module named 'fabrica'`:** la terminal está en otra carpeta. Volvé a la del laboratorio con `cd`.
- **`IndentationError` o `TabError`:** una línea tiene espacios de más o de menos, o usaste la tecla Tab. Escribí espacios. El `if` va alineado con la línea `intentos = intentos + 1`, y el `return`, cuatro espacios más adentro.
- **`NameError`:** hay un nombre mal escrito. El mensaje dice cuál y en qué línea.
- **`<desde> y <hasta> tienen que ser números enteros`:** escribilos sin puntos ni comas: `1798047000`.
- **`No apareció` con un token de `segundos`:** revisá que `python3 comprobar.py` dé `bien` en `buscar` y que `desde` y `hasta` salgan de la hora aproximada de ese token.
- **Tarda demasiado:** Ctrl-C lo corta. Con `milisegundos` se prueban mil semillas por segundo de la ventana: usá solo media hora.

Para empezar de nuevo, cambiale el nombre a `trabajo/busqueda.py` y corré `preparar.py` otra vez.

## Mantenimiento

`preparar.sh` y `check.sh` hacen lo mismo que `preparar.py` y `comprobar.py`. `bash probar.sh` resuelve la práctica en una carpeta temporal, fabrica y busca tokens de las tres clases y comprueba que las salidas guardadas en la práctica se repitan con la versión de Python instalada. No toca `trabajo/`.
