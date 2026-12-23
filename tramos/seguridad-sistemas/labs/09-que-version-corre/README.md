# Qué versión corre

Comprobás la firma de un índice de Debian, decidís en ocho casos si un fallo alcanza a la versión instalada y reemplazás un programa mientras corre. Los casos son de una cooperativa ficticia de apicultores, con programas y fallos inventados. La firma y `/proc` son los de tu máquina.

Hace falta una máquina virtual con Debian 13 y Python 3 (`sudo apt install python3`). Se trabaja con tu usuario, dentro de `trabajo/`: nada cambia los archivos del sistema. Sin máquina virtual, la práctica trae las salidas guardadas.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con los ocho casos y tu hoja de respuestas |
| `check.sh` | Revisa la firma, los casos y el proceso. No dice las respuestas |
| `comprobar.py` | Lo usa `check.sh` |
| `casos.py` | Arma los casos. Abrilo después de contestar |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
bash check.sh firma
bash check.sh versiones
bash check.sh proceso
```

`bash check.sh`, sin nada más, revisa las tres partes. Contesta `bien`, `REVISAR` o `NO PUDE`: esto último, cuando falta algo para comprobar. `bash preparar.sh 8` arma siempre la ronda 8. Para empezar otra, cambiale el nombre a `trabajo/`.

## Si algo falla

- **`cp: cannot stat '/var/lib/apt/lists/…'`**: tu máquina todavía no bajó el índice, o la rama es otra. Corré `sudo apt update` y mirá los nombres con `ls /var/lib/apt/lists/`.
- **`cp: target … Not a directory`**: hay dos índices de esa rama, de dos espejos. Copiá uno solo, con su nombre completo.
- **`sqv: command not found`**: no es Debian 13, o `apt` usa otro programa. Comprobalo con `cat /etc/os-release`.
- **El índice sin tocar no verifica**: volvé a copiarlo. Si sigue, corré `sudo apt update` y leé el mensaje: `apt` hace la misma comprobación.
- **`apt-get download` no encuentra el paquete**: hace falta conexión. Sin ella, seguí con las salidas guardadas y anotá «leído».
- **`$pid` está vacío o es de otro proceso**: la variable vale solo en la terminal donde la guardaste. `pgrep -f programa/balanza` muestra los números de las que están corriendo.
- **`check.sh proceso` nombra un proceso que no esperabas**: quedó una `balanza` de antes. Cerrala con `kill` y su número.
- **`Text file busy`**: escribiste encima de un programa que está corriendo. Se copia con otro nombre y se reemplaza con `mv`.

Al terminar, cerrá la balanza con `kill $pid` y borrá `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal y prueba el verificador con trabajos que valen y con otros que no. En Ubuntu usa una clave y un índice hechos para la ocasión. Con el `Dockerfile`, el CI la repite en Debian 13, con el índice, las claves y el `sqv` de verdad, y mira qué deja en uso `apt` cuando reemplaza un programa y una biblioteca. Quien estudia no necesita Docker.
