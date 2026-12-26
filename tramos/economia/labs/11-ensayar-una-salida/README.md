# Ensayar una salida

El laboratorio de la clase 11 de Economía y organizaciones. Pasa a CSV una exportación en JSON con 200 inscripciones, la vuelve a leer y la compara. La escuela de música, sus proveedores y sus inscripciones son inventados.

**Qué hace falta:** Linux o macOS, con Bash y Python 3.9 o posterior. No pide `sudo`, no instala nada y no usa la red. En Windows sirve WSL o una máquina virtual con Linux.

Desde la raíz de tu copia del camino:

```sh
cd tramos/economia/labs/11-ensayar-una-salida
bash preparar.sh
cd trabajo
```

`preparar.sh` copia `inicial/` a `trabajo/`. Si `trabajo/` ya existe, no la toca: para empezar de cero, movela a otro lado.

| En `trabajo/` | Qué es |
| --- | --- |
| `exportacion.json` | Lo que entregó el proveedor. No lo cambies |
| `pantalla.txt` | Lo que muestra el programa del proveedor para tres inscripciones |
| `pasar.py` | Lee `exportacion.json` y escribe `salida.csv` |
| `volver.py` | Vuelve a leer los dos archivos y compara la cantidad de registros y la suma de las cuotas. `python3 volver.py prueba.csv` usa otro CSV |

## El verificador

```sh
bash ../check.sh
bash ../check.sh prueba.csv
```

Se corre desde `trabajo/`. Compara el CSV con la exportación original, registro por registro y dato por dato, y no cambia nada. Cada diferencia empieza con `FALLA`, y termina con 0 solo si no hay ninguna. Si el CSV lo hiciste con tu propio programa, también sirve: acepta filas y columnas en otro orden, columnas de más, y coma, punto y coma o tabulación como separador.

No mira qué le falta a la exportación, ni tus predicciones, ni el resto de la práctica. Eso se comprueba con la pantalla y con la solución.

## Si algo falla

- `No such file or directory` o `can't open file`: no estás en `trabajo/`.
- `No existe trabajo/salida.csv`: falta correr `python3 pasar.py`.
- `KeyError: 'cuota'` en `volver.py`: el CSV no tiene esa columna, o no usa comas. Suele pasar si lo guardó una hoja de cálculo.
- `0001: no está`, y lo mismo con muchos otros: una hoja de cálculo quitó los ceros de `0001`. Volvé a correr `python3 pasar.py`.
- Cambiaste `exportacion.json` sin querer: copialo de nuevo con `cp ../inicial/exportacion.json .`

## Mantenimiento

`bash probar.sh` corre la práctica en una carpeta temporal y compara las salidas con las de la solución. También prueba que `check.sh` acepte otras formas válidas del CSV y rechace las que perdieron algo.
