# Las reglas de un consultorio

Un programa corto en Python que arma una base de SQLite con tus tablas y prueba filas contra ella: cuáles entran, cuáles no y qué restricción las frena. No abre conexiones de red, no necesita permisos de administrador y escribe solo en `trabajo/`. El consultorio, las personas y los documentos son inventados.

Hacen falta:

- **Python 3.9 o más nuevo**, con SQLite 3.37 o más nuevo adentro. El programa avisa si es más viejo.
- **La consola `sqlite3`**, 3.37 o más nueva, para la parte de las conexiones. En Debian y Ubuntu se instala con `sudo apt install sqlite3`. macOS ya la trae. Para Windows está en la [página de descargas](https://www.sqlite.org/download.html), en el paquete `sqlite-tools`.
- **Bash**, para `preparar.sh` y `check.sh`.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/08-restricciones
bash preparar.sh
```

`preparar.sh` crea `trabajo/reglas.sql`, con las tablas para completar, y `trabajo/filas.sql`, con las filas de prueba. `base.sql` son los datos que el consultorio ya tiene y `ejemplo.sql`, la base de pianos de las lecturas.

| Orden | Qué hace |
| --- | --- |
| `python3 turnos.py reglas` | Prueba las reglas 1 a 9 con filas al azar |
| `python3 turnos.py filas` | Prueba tus filas, cada una en una base recién armada |
| `python3 turnos.py crear` | Deja la base en `trabajo/consultorio.db`. Si ya estaba, la arma de nuevo |
| `bash check.sh` | Las dos primeras juntas, con tres filas válidas y diez que no |

`reglas` y `filas` aceptan otros archivos: `python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-2.sql`.

- **«todas dieron lo previsto»:** salió con 0. Puede no ser lo mismo que dice la solución: hay más de una forma de escribir una regla.
- **«Regla 3: entró…»** o **«no entró…»:** esa regla frena de menos o de más. Salió con 1.
- **`<- ENTRÓ`** o **`<- NO ENTRÓ`:** tu fila hizo lo contrario de lo que dice su letra. Salió con 1. En la parte 5 de la práctica puede ser justo lo que buscabas.
- **Cualquier otro mensaje:** no pudo leer un archivo, o la base no entendió algo. Salió con 2 y dice dónde.

El programa activa siempre las claves foráneas. Que algo falle acá no dice que falle en otra conexión.

**Sin la consola `sqlite3`:** desde Python 3.12, `python3 -m sqlite3 trabajo/consultorio.db` abre una parecida. Muestra las filas entre paréntesis, `(0,)` en vez de `0`, y los errores con otro comienzo. También sirve para `trabajo/pianos.db`: creá ese archivo pegando el contenido de `ejemplo.sql`.

**Sin Bash:** creá la carpeta `trabajo`, copiá adentro `reglas-inicio.sql` como `reglas.sql` y `filas-inicio.sql` como `filas.sql`, y usá `python3 turnos.py completo` en lugar de `check.sh`. En Windows el comando puede ser `py`.

Si le pasás la orden a `sqlite3` en el mismo renglón, en vez de escribirla adentro de la consola, el error empieza de otra manera. Lo que sigue es igual.

Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

## Mantenimiento

`bash probar.sh` resuelve la práctica en una carpeta temporal, saca cada restricción por separado para ver que avise esa regla y no otra, y repite la prueba de las conexiones. Si está la consola, comprueba también los mensajes que citan las lecturas. No toca `trabajo/`.
