# Qué queda de un archivo borrado

Caso ficticio. En la Radio Comunitaria Totoral, la lista de socios ya no aparece en un disquete. Acá está la imagen de ese disquete, con dos archivos a la vista y tres borrados. Se leen las entradas a mano, se predice qué va a volver y se compara lo recuperado con el hash de antes.

Hace falta Python 3.9 o posterior. **No hace falta** una máquina virtual, ser root ni instalar nada: `leer.py` lee la imagen sin montarla. Quien ya tenga Sleuth Kit puede usar `fls`, `istat` e `icat`.

Ocupa unos 3 MB. No usa la red.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `preparar.py` | Crea `trabajo/`, con la imagen y tres archivos para completar. |
| `disquete.sha256` | El hash de la imagen. |
| `leer.py` | Lee la imagen: `fls` lista los nombres, `istat` muestra los metadatos, `icat` saca un contenido y `xxd` muestra bytes. |
| `revisar.py` | Revisa la tabla, lo recuperado, el informe y el hash. |
| `comun.py` | Cómo se lee cada archivo. |
| `armar.py` | Arma la imagen. **Tiene las respuestas:** abrilo recién al final de la parte 6. |
| `ejemplo/salidas.txt` | Lo que da `leer.py` en toda la práctica. También tiene las respuestas: miralo después de probar. |
| `solucion/` | La tabla, el informe y la bitácora resueltos, en español y en inglés (`.en`). |

`probar.py`, `probar.sh` y `prueba-debian/` son para quien mantiene la clase.

## Qué tiene la imagen

Es un disquete de 1,44 MB con FAT12, en un archivo de 1.474.560 bytes. Tiene cinco archivos de texto inventados, y nada de lo que hay adentro es un programa. El caso pasa en septiembre de 2027. En un disquete usado, el sistema elige dónde escribe cada archivo. Acá lo elige `armar.py`, para que se vean tres casos distintos.

## Usarlo

```sh
python3 preparar.py
cp trabajo/original.img trabajo/copia.img
python3 leer.py xxd trabajo/copia.img 9728 160
python3 leer.py fls trabajo/copia.img
python3 leer.py istat trabajo/copia.img ENTRADA
python3 leer.py icat trabajo/copia.img ENTRADA > trabajo/recuperado-ENTRADA.txt
python3 revisar.py entradas
python3 revisar.py prediccion
python3 revisar.py recuperados
python3 revisar.py
```

`ENTRADA` es el número que da `fls`. `python3 preparar.py hash ARCHIVO` calcula un SHA-256 si no tenés `sha256sum`. Con `python3 preparar.py en`, los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`.

## Qué revisa `revisar.py`

- **`entradas`:** el nombre, el tamaño y el primer cluster, contra los 32 bytes de cada entrada.
- **`prediccion`:** los clusters que ocupaba cada archivo y cuáles están ocupados hoy. De la predicción mira solo que esté.
- **`recuperados`:** que lo que sacaste sea lo que da `icat`, y si su hash es el de antes de borrar. Si tu predicción no se cumplió, te lo pregunta y no lo cuenta como error.
- **`informe`:** que el informe y la bitácora estén completos. No dice si una frase afirma de más.
- **`imagen`:** que el original y la copia tengan el hash del comienzo.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar.

## Si algo falla

- **«Ya existe trabajo/»**: para empezar otra vez, cambiale el nombre a esa carpeta.
- **«No pude leer»**: `leer.py` no encontró un FAT12 en ese archivo, o no hay un archivo en esa entrada. Fijate que sea `trabajo/copia.img` y que el número vaya de 3 a 7.
- **«Permission denied» al escribir en `original.img`**: está protegida a propósito. Trabajá sobre `copia.img`.
- **«copia.img cambió»**: algo escribió en ella. Anotá qué corriste, borrala y copiala otra vez.
- **«son sectores: restales 31»**: copiaste los números de `istat` sin pasarlos a clusters.
- **«no es lo que icat saca de la entrada»**: el archivo se guardó desde un editor, o salió de otra entrada. Sacalo de nuevo.
- **Un renglón tiene más columnas de las que van**: hay una coma suelta en un texto. Ponelo entre comillas dobles. Si adentro ya hay comillas, van dos seguidas: `""`.
- **`xxd` no existe**: usá `python3 leer.py xxd trabajo/copia.img 9728 160`.
- **En Windows, los archivos recuperados no coinciden**: algunas versiones de PowerShell cambian los bytes al guardar con `>`. Usá la terminal de una máquina virtual con Linux. No probamos la práctica en Windows.

Al terminar podés borrar `trabajo/`.

## Mantenimiento

`bash probar.sh` corre con un usuario común, sin `sudo`, en menos de un minuto. Vuelve a armar la imagen, compara las salidas publicadas con las reales, prueba entregas válidas distintas y rechaza las que tienen errores previsibles.

En el CI, además, corre los comandos publicados de Sleuth Kit y `xxd` en un contenedor Debian 13, muestra la salida completa y exige que `leer.py` dé lo mismo, byte por byte. Las salidas de `ejemplo/salidas.txt` y de la solución son de `leer.py`, no de Sleuth Kit.

La práctica no se probó de punta a punta en una máquina virtual con Debian 13 ni en Windows.
