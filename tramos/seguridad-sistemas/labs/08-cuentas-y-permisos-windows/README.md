# Decidir un acceso como Windows

Caso ficticio. Un taller que restaura bandoneones comparte archivos en una computadora con Windows. El laboratorio trae los tokens y las listas de permisos como datos de Python, y vos escribís la función que decide. No hace falta Windows y no se toca ningún permiso de tu máquina.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada, no usa la red ni hacen falta permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con `acceso.py` para completar y `respuestas.txt`. |
| `caso.py` | Los tokens, las listas y los seis pedidos. Es para leer. |
| `check.sh` | Revisa tus respuestas a mano y tu función. Dice qué mirar, no la respuesta. |
| `resuelto.py` | La función ya resuelta. Abrila después de intentar la tuya. |

`revisar.py` lo usa `check.sh`. `probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/respuestas.txt
nano trabajo/acceso.py
bash check.sh
bash check.sh tabla
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash check.sh mano` revisa solo las respuestas; `bash check.sh funcion`, solo la función.

En `respuestas.txt` va una línea por pedido, como `9 permitido 4` o `9 negado ninguna`.

## Qué no calcula

La función mira el token y la lista, nada más. Deja afuera los niveles de integridad, los privilegios, los derechos de la cuenta dueña, los permisos de una carpeta compartida por red y los permisos menores que un programa pide al abrir un archivo. Sirve para entender la regla, no para auditar una máquina.

## Si algo falla

- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a esa carpeta.
- **«No encuentro trabajo/»**: corré `bash preparar.sh` desde esta carpeta. `pwd` muestra en cuál estás.
- **«falta, o no se entiende»**: la línea tiene que tener el número, el resultado y la entrada o `ninguna`.
- **«Falta completar decidir»**: la función todavía devuelve `None` en el pedido 1. Fijate que hayas guardado y que tu `return` tenga dos cosas separadas por una coma.
- **«sin respuesta»**: en ese caso tu función no llegó a ningún `return` con dos valores. Suele faltar el del final, después del bucle.
- **`IndentationError`**: en Python, las líneas de adentro de una función o de un bucle empiezan con espacios, alineadas. El mensaje dice qué línea mirar.
- **`TypeError` con `None`**: el archivo sin lista llega como `None` y no se puede recorrer. Resolvelo antes del bucle.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal: revisa respuestas buenas y cambiadas, dos funciones correctas escritas de distinta manera y 11 equivocadas, cada una por una regla. Tarda unos segundos.

Los casos al azar cambian en cada corrida. `SEMILLA=8 bash check.sh` repite siempre los mismos.
