# Probar una clave contra una planilla

Una planilla ficticia de préstamos, en un archivo SQL donde se cambia una sola línea, y una ronda nueva con filas sorteadas. No abre conexiones, no necesita permisos de administrador y no deja nada fuera de `trabajo/`.

Hace falta la consola `sqlite3`, versión 3.37 o más nueva. Para `preparar.sh` y `check.sh`, además, Bash y Python 3.7 o más nuevo.

Desde la raíz de tu copia del camino:

```sh
cd tramos/datos/labs/01-claves
sqlite3 --version
bash preparar.sh
```

`preparar.sh` crea la carpeta `trabajo/` con tres archivos:

- `prestamos.sql`: la planilla de la clase. Cambiá solo la línea `PRIMARY KEY`.
- `ronda.sql`: nueve préstamos sorteados, con la misma tabla.
- `respuestas.txt`: un renglón por clave para completar.

Para cargar la planilla en una base que desaparece al terminar:

```sh
sqlite3 :memory: < trabajo/prestamos.sql
```

En PowerShell: `sqlite3 :memory: ".read trabajo/prestamos.sql"`.

Un aviso `UNIQUE constraint failed` dice que una fila repite los valores de la clave. Esa fila no entró, y la consola siguió con las demás. Si hubo algún aviso, `sqlite3` sale con 1. Según la versión, el aviso empieza con `Runtime error near line`, `Error: near line` o `Error near line`.

Para comprobar tus respuestas sobre la ronda:

```sh
bash check.sh
```

- **`bien`** en las cinco claves: salió con 0. En los recibos vale cualquier par que descarte la clave.
- **`MAL`**: el renglón dice qué no coincide, sin dar la respuesta. Salió con 1.
- **Cualquier otro mensaje**: no pudo leer un archivo o un renglón. Salió con 2.

Que las respuestas coincidan no dice que una clave sea buena. Dice qué pasa con esas nueve filas.

`bash preparar.sh 1` arma la ronda impresa en la práctica. Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

Si no tenés Bash, copiá `prestamos.sql` a otra carpeta y trabajá sobre la copia. Para la ronda, creá la carpeta con `python3 ronda.py armar` y revisala con `python3 ronda.py revisar`. En Windows el comando puede ser `py` en lugar de `python3`.

## Mantenimiento

`bash probar.sh` carga la planilla con cada clave en una carpeta temporal y comprueba qué filas entran. También resuelve trece rondas con la propia base, compara el resultado con `check.sh` y prueba que cada respuesta equivocada tenga su aviso. No toca `trabajo/`.
