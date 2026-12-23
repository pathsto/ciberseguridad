# Contar intentos con una huella recortada

Caso ficticio. Un taller de vitrales publica plantillas de corte con una lista de huellas SHA-256. Sirve para contar cuánto cuesta que dos archivos coincidan y para ver cuándo un control da `OK` con un archivo cambiado. Todo queda en tu máquina y nada usa la red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

**Las huellas recortadas a 6 dígitos son una demostración insegura.** No las uses para proteger nada.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `huella.py` | Muestra la huella de los archivos que le digas: los primeros 6 dígitos y después la huella entera. |
| `intentos.py` | Cuenta los intentos de las dos búsquedas. `buscar_dado` está sin hacer: la completás vos. |
| `resuelto.py` | Trae `buscar_dado` ya resuelta. Abrila después de intentar la tuya. |
| `preparar.sh` | Crea `trabajo/`, con las plantillas, su lista y seis situaciones para decidir. |
| `check.sh` | Compara tus respuestas de la parte 5 con esas situaciones y dice qué revisar. |

`situaciones.py` lo usan los dos últimos: abrilo después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 huella.py trabajo/publicado/roseton.csv
python3 intentos.py pares
python3 intentos.py dado
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 3` arma siempre la ronda 3. Para empezar otra, cambiale el nombre a `trabajo/`.

## Si algo falla

- **`FileNotFoundError` o «No such file or directory»**: el archivo no está en la carpeta donde estás parado. `pwd` muestra cuál es. Los programas se corren desde la carpeta del laboratorio, y los controles de la parte 4, desde `trabajo/publicado`.
- **`sha256sum: command not found`**: en macOS usá `shasum -a 256` en su lugar.
- **`IndentationError`**: en Python, las líneas de adentro de una función empiezan con espacios, y tienen que estar alineadas. El mensaje dice qué línea mirar.
- **«Falta completar buscar_dado»**: la función todavía devuelve `None`. Fijate que hayas guardado el archivo y que tu `return` tenga los dos resultados, separados por una coma.
- **«Ese texto no sirve»**: tu función terminó con un texto que no coincide. Revisá que compares con `recortada(DADO)`, y no con `DADO`.
- **La búsqueda no termina**: puede ser mala suerte o un error. Cortala con Ctrl-C y corré `python3 intentos.py dado 1`, que pide solo 857.804 intentos. Si tampoco termina, revisá que `intentos` aumente adentro del bucle y que el texto cambie en cada vuelta.
- **Agregaste la pieza dos veces, o la lista quedó mal**: cambiale el nombre a `trabajo/` y empezá la parte 4 de nuevo con `bash preparar.sh`.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal: cuenta las 20 rondas, completa `buscar_dado`, cambia una plantilla y su lista, y resuelve 42 rondas de situaciones. Tarda entre medio minuto y unos pocos minutos, según la máquina.

Los conteos no cambian de una máquina a otra, porque los textos que se prueban son siempre los mismos. Solo cambia el tiempo.
