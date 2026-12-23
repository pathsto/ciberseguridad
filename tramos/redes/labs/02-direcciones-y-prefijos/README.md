# Repartir un bloque de direcciones

Un programa corto en Python que dice si un reparto de direcciones cumple las condiciones de un caso. No abre conexiones, no cambia la red de tu máquina y no necesita permisos de administrador ni internet. Los dos casos son ficticios.

Hace falta Python 3.7 o más nuevo. Para `preparar.sh` y `check.sh`, además, Bash.

Desde la raíz de tu copia del camino:

```sh
cd tramos/redes/labs/02-direcciones-y-prefijos
python3 --version
bash preparar.sh
```

`preparar.sh` crea la carpeta `trabajo/` con un archivo por caso. Escribí en cada uno un renglón por red, con el nombre, un espacio y la red con su prefijo. Los nombres y la cantidad de equipos están en `casos/`.

Para comprobar un reparto:

```sh
python3 reparto.py casos/escuela.txt trabajo/escuela.txt
```

Para comprobar los dos:

```sh
bash check.sh
```

- **`bien`** en cada red y «El reparto cumple las cuatro condiciones»: salió con 0. Puede no ser el mismo reparto que el de la solución: más de uno es válido.
- **`MAL`**: el renglón dice qué red y qué condición falla. Salió con 1.
- **Cualquier otro mensaje**: no pudo leer un archivo o un renglón. Salió con 2. Revisá el nombre del archivo y que cada renglón tenga dos partes.

Que un reparto cumpla las condiciones no dice nada de cómo están configurados los equipos de una red: el programa solo lee tu archivo.

Si no tenés Bash, creá `trabajo/escuela.txt` y `trabajo/cooperativa.txt` con un editor y corré `reparto.py`. En Windows el comando puede ser `py` en lugar de `python3`.

Para empezar de nuevo, mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

## Mantenimiento

`bash probar.sh` resuelve los dos casos en una carpeta temporal, prueba que se acepten varios repartos válidos y que cada condición falle por separado. No toca `trabajo/`.
