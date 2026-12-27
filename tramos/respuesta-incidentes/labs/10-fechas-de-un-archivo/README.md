# Las fechas de un archivo

Hacés ocho operaciones con un archivo propio, mirás qué fechas cambian y después usás esas reglas para decidir qué historias son posibles en seis archivos inventados. No toca nada fuera de `trabajo/`, no usa la red y no pide ser root.

Hacen falta Linux y Python 3.9 o posterior, y `stat`, `cp`, `mv`, `tar` y `touch`, que ya vienen. Ocupa menos de 1 MB.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `fechas.py` | Prepara la práctica, muestra las cuatro fechas de un archivo y repite las diez pruebas. |
| `revisar.py` | Revisa lo que escribiste. |
| `comun.py` | Cómo se lee cada archivo. |
| `datos.py` | Las seis fichas. **Tiene las respuestas:** para después. |
| `ejemplo/macos-apfs.txt` | Una corrida guardada en macOS. Muestra resultados: miralo después de la parte 4. |
| `solucion/` | Los archivos de la solución, en español y en inglés. Para después. |

`preparar` crea `trabajo/`, con `carpeta/` para las pruebas a mano, `prediccion.csv`, `observado.csv`, `fichas.txt`, `fichas.csv` y `bitacora.csv`. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 fechas.py preparar
python3 revisar.py prediccion
python3 fechas.py mirar trabajo/carpeta/grilla.txt
python3 fechas.py repetir
python3 revisar.py observado
python3 revisar.py fichas
python3 revisar.py bitacora
python3 revisar.py
```

`mirar` sirve cuando ya creaste `grilla.txt`. `repetir` hace las diez pruebas en `trabajo/repeticion/`, no en tu carpeta, y guarda el resultado en `trabajo/repeticion.csv`. El último comando revisa todo. Con `python3 fechas.py preparar en`, los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`.

## Qué revisa `revisar.py`

- **`prediccion`:** que esté completa. No dice si acertaste.
- **`observado`:** la compara con la repetición en tu misma computadora. Una diferencia sin nota es `FALLA`. Con nota, vale lo que viste. Después te muestra qué habías predicho distinto.
- **`fichas`:** que las historias posibles sean todas las que cierran y ninguna más, y que cada descarte nombre una fecha que no cierra.
- **`bitacora`:** que la entrada 1 siga igual y que haya una corrección y una pregunta.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. **No lee si `otro_dato` es bueno ni si tu corrección dice de más:** eso lo comparás con la solución.

## Dónde da otra cosa

- **macOS, con APFS:** la fecha de nacimiento también queda atrasada con `cp -p`, `tar` y `touch`. La corrida de `ejemplo/macos-apfs.txt` es del 27 de diciembre de 2026, con macOS 26.4. Ahí `stat` tiene otras opciones: usá `python3 fechas.py mirar`.
- **Un disco montado con `noatime`:** ninguna lectura mueve la fecha de acceso. `repetir` muestra las opciones arriba.
- **Una carpeta compartida con otro sistema, o un pendrive:** puede faltar el nacimiento o el detalle de la hora. Hacé la práctica en el disco de Linux.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta que dice el paso. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: cambiale el nombre a esa carpeta para empezar de nuevo.
- **Hiciste una operación de más o te salteaste una**: borrá lo que hay en `trabajo/carpeta/` y empezá la parte 3 desde `crear`.
- **`Birth: -`**: tu sistema no guarda esa fecha o `stat` no la muestra. Anotá `-`, y en `nota`, cuál es.
- **`cat` movió la fecha de acceso las dos veces**: puede ser una opción de montaje, o que haya pasado más de un día. Anotá lo que viste.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **Una planilla cambió las horas**: abrí los `.csv` con un editor de texto.

Al terminar podés borrar `trabajo/`.

## Mantenimiento

`bash probar.sh` corre con un usuario común, en alrededor de un minuto. Hace las diez pruebas, corre los comandos de las partes 3 y 4 de la práctica, aplica cada historia de las fichas con reglas escritas aparte y prueba entregas válidas y equivocadas. En el CI, que usa Ubuntu 24.04, exige que el disco sea ext4 con `relatime` y que la tabla publicada sea la que da ese sistema.
