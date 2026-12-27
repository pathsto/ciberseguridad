# Una copia que se pueda comprobar

Caso ficticio. En la Radio Comunitaria Totoral, a la computadora `grilla` se le cortó la corriente. Se copia su disco, se monta la copia de cuatro maneras para ver cuáles la cambian y se compara con otra copia que no coincide.

**Con máquina virtual** necesitás Debian 13, Python 3.9 o posterior y una cuenta que pueda usar `sudo`. Todo corre adentro de la máquina virtual. `sudo` hace falta solo para montar, desmontar y leer los mensajes del kernel. **Sin máquina virtual**, alcanza con Python en tu computadora: hay una corrida guardada en `ejemplo/`.

Ocupa unos 120 MB. No usa la red.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `disco.py` | Crea el disco, despliega el ejemplo, crea la copia que no coincide y dice qué hay en una posición. |
| `revisar.py` | Revisa la ficha, las predicciones, los montajes y las diferencias. Siempre vuelve a calcular el hash del original. |
| `comun.py` | Cómo se lee cada archivo. |
| `ejemplo/` | Las salidas guardadas. No abras `montajes.txt` ni `completar.txt` antes de predecir. |

`probar.py`, `probar.sh` y `prueba-debian/` son para quien mantiene la clase.

## Qué tiene el disco

`python3 disco.py crear` arma `trabajo/original.img`, una imagen ext4 de 16 MB, sin ser root:

1. Siete textos en `programacion/` y dos en `notas/`. Cada uno empieza con una marca, como `TOTORAL-GRILLA`.
2. Borra uno de `notas/`. Su texto queda en espacio libre.
3. Agrega `programacion/ultimo-cambio.txt`, pero deja el cambio de la carpeta **solo en el journal**, sin pasar a su lugar. Así queda un disco ext4 cuando se corta la corriente en ese momento.

Son textos inofensivos. No es un disco de verdad que se apagó de golpe: lo arma el programa, con las herramientas de ext4 (`mke2fs` y `debugfs`), para que siempre quede algo pendiente. En Debian vienen con el sistema.

Crea también `montajes.csv`, `ficha.txt` y `diferencias.txt`, para completar, e `inicio.json`, con el hash del original para corregirte.

## Usarlo

```sh
python3 disco.py crear
python3 revisar.py ficha
python3 revisar.py predicciones
python3 revisar.py montajes
python3 disco.py otra
python3 disco.py donde POSICION
python3 revisar.py diferencias
python3 revisar.py
```

`python3 disco.py ejemplo` reemplaza a `crear` y a `otra` para quien trabaja con las salidas guardadas. `python3 disco.py hash ARCHIVO` calcula un SHA-256 si no tenés `sha256sum`. Con `crear en` o `ejemplo en`, los mensajes salen en inglés. Con Bash también sirven `bash preparar.sh` y `bash check.sh`.

## Qué revisa `revisar.py`

- **El original:** que su hash sea el del comienzo. Lo mira cada vez.
- **`ficha`:** que `copia.img` sea igual al original; que los tres hashes sean los que dan los archivos, enteros, solos o como los muestra `sha256sum`; que estén el programa con su versión, quién la hizo y las dos horas, con su huso y en orden.
- **`predicciones`:** que las cuatro estén, con su motivo. No dice si acertaste. La primera vez guarda una copia.
- **`montajes`:** que `cambio` diga lo mismo que el hash de cada copia, y que en `escribir.img` y `ro.img` ya no quede nada pendiente. Con el ejemplo, lo compara con `ejemplo/montajes.txt`.
- **`diferencias`:** que la cantidad y las posiciones sean las de `cmp -l`, que cuenta desde 1. Las dos frases las comparás vos con la solución.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar.

## La corrida de ejemplo

Es del 27 de diciembre de 2026, en un Ubuntu 26.04 y con una cuenta común. Son salidas reales, con dos aclaraciones:

- **Los cuatro montajes son de otra corrida, con el mismo disco.** `ejemplo/montajes.txt` se hizo en el CI de GitHub, en un contenedor Debian 13 con el kernel del servidor, 7.0.0-1018-aws, y no en un Debian 13 completo. Que `directo.img` no monte es lo que pasó ahí; con otro kernel puede ser distinto. Ahí todo corre como root, sin `sudo`, y la carpeta del laboratorio es `/copia/lab`. El número de `/dev/loop` y los segundos que `dmesg` muestra entre corchetes cambian en cada máquina.
- **Los archivos de `archivos.txt` se sacaron con `debugfs`**, que lee la imagen sin montarla y sin completar el journal, y no con `cp`.

Ese Ubuntu trae `dd` y `sha256sum` de otro proyecto, uutils, y no los de GNU que trae Debian 13. Los hashes no dependen de eso.

## Si algo falla

- **«No encuentro mke2fs» o «debugfs»**: no estás en Linux o falta el paquete `e2fsprogs`. Usá las salidas guardadas.
- **«Ya existe trabajo/»**: para empezar otra vez, cambiale el nombre a esa carpeta.
- **«Permission denied» en `dd`**: diste vuelta `if=` y `of=`. El original se salvó. Corregí el comando.
- **«a password is required» o «is not in the sudoers file»**: tu cuenta no puede usar `sudo`. Usá una que pueda, o las salidas guardadas.
- **Un paso falló con algo montado**: corré `sudo umount trabajo/montaje`. Después `losetup --list`, buscá el renglón de tu copia y soltá ese dispositivo con `sudo losetup --detach /dev/loopN`, con su número.
- **«target is busy» al desmontar**: hay una terminal o una ventana abierta en `trabajo/montaje`. Cerrala o salí de la carpeta.
- **`mount` dice «mount point does not exist»**: falta `mkdir trabajo/montaje`.
- **`directo.img` montó**: miralo con `losetup --list`. Si en `BACK-FILE` ya estaba esa copia, había quedado un dispositivo de antes, que permitía escribir. Soltalo, borrá `directo.img` y repetí el paso.
- **«su journal sigue pendiente»**: esa copia no se montó, o se montó sobre un dispositivo de solo lectura. Borrala y repetí el paso.
- **El original cambió**: no se arregla. Anotá qué hiciste, cambiale el nombre a `trabajo/` y empezá otra vez. En un caso real también se anota.
- **Los mensajes de `cmp` o de `mount` salen en español**: tu sistema está en español. Dicen lo mismo.

Para terminar, comprobá con `losetup --list` que no quede ningún dispositivo con archivos de `trabajo/`. Después podés borrar esa carpeta.

## Mantenimiento

`bash probar.sh` corre con un usuario común, sin `sudo`, en menos de un minuto. Crea discos, prueba entregas válidas distintas y rechaza las que tienen errores previsibles. Ahí los montajes se imitan con `e2fsck`.

En el CI, además, corre los bloques de comandos de la práctica, tal como están publicados, en un contenedor de Debian 13 donde sí se monta. Lo hace dos veces: con un disco nuevo y con el de `ejemplo/`. De esta última muestra la salida completa, con la versión del kernel. Un contenedor usa el kernel del equipo donde corre: ahí es el del servidor de GitHub, no el de Debian 13. Quien publica tiene que mirar que esa parte haya pasado. La práctica en una máquina virtual con Debian 13 no se probó de punta a punta. Tampoco se probaron Windows ni macOS.
