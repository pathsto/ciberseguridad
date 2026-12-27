# Solución: el disco de la grilla

Tus frases pueden ser otras. Las salidas de esta página salen de la corrida de ejemplo del laboratorio, del 27 de diciembre de 2026, en un Ubuntu 26.04. **Los cuatro montajes son de otra corrida**, con el mismo disco: se hicieron en el CI de GitHub, el servicio que prueba los laboratorios, en un contenedor Debian 13 con el kernel del servidor, 7.0.0-1018-aws. No es un Debian 13 completo, que trae otro kernel. En tu máquina van a ser otros los hashes, las horas y las posiciones, porque cada disco se crea de nuevo.

## 1. Leer en inglés qué se cuida

- **Qué trae de más una imagen:** el espacio libre y lo que sobra al final de cada archivo, «including free space and slack space». Ahí puede haber restos de lo borrado.
- **Los tres momentos:** del original antes de copiar, de la copia después, y del original otra vez.
- **El bloqueador de escritura:** es un aparato o un programa que impide que la computadora escriba en el disco conectado.
- **ext4 con `-r`:** puede escribir igual, porque completa el journal: «ext3 and ext4 will replay the journal if the filesystem is dirty». Propone montar con `ro,noload` o poner el dispositivo en solo lectura.
- **Qué envejeció:** valen dos de estas: recomendar SHA-1; decir que los bloqueadores por programa existen solo para MS-DOS y Windows; los conectores IDE y SCSI, los disquetes y varios de los productos que nombra.

## 2. El permiso de solo lectura

Protege contra un descuido **con tu cuenta**: si das vuelta `if=` y `of=`, `dd` contesta «Permission denied» y no pisa el original. No protege contra root, que puede escribir igual, ni contra vos si cambiás el permiso. Por eso el original no aparece en ningún comando con `sudo`.

## 3. Copiar y mostrar que nada cambió

Los tres tienen que ser iguales. De `ejemplo/copia.txt`:

```text
$ sha256sum trabajo/original.img
7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa  trabajo/original.img
$ dd if=trabajo/original.img of=trabajo/copia.img bs=1M
16+0 records in
16+0 records out
16777216 bytes (17 MB, 16 MiB) copied, 0.011793 s, 1.5 GB/s
```

Son 16 pedazos de 1 MB. `dd` muestra 17 y 16 porque cuenta de dos maneras: en miles y en múltiplos de 1024.

- Si la copia no diera igual al primero, no sería fiel.
- Si el tercero no diera igual al primero, algo cambió el original entre los dos.

La ficha de esa corrida:

```text
original: trabajo/original.img
copia: trabajo/copia.img
programa: dd (uutils coreutils) 0.10.0
hora_inicio: 2026-12-27T04:12:49Z
hora_fin: 2026-12-27T04:12:49Z
hash_original_antes: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
hash_copia: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
hash_original_despues: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
quien: corrida de ejemplo
```

Las dos horas son iguales porque el disco es muy chico. **Mirá el programa:** ese Ubuntu trae un `dd` de otro proyecto. En Debian 13 vas a ver `dd (coreutils)` y otro número. Por eso se anota lo que contesta el programa, y no solo «dd».

`python3 revisar.py ficha` contesta:

```text
bien   el original tiene el mismo hash que al empezar
bien   copia.img es igual al original
bien   ficha: «hash_original_antes» coincide
bien   ficha: «hash_copia» coincide
bien   ficha: «hash_original_despues» coincide
bien   ficha: las horas están en orden
```

Una entrada de bitácora posible:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2026-12-27T04:12:49Z,2026-12-27T04:20:00Z,ivan,accion,Copió el disco de grilla con dd,Se estudia la copia y no el original,"ficha.txt, sha256 7f36a27e…",
```

En la tuya va tu nombre, o el de quien hizo la copia.

## 4. Cuatro maneras de montar

| Copia | ¿Cambia? | Por qué |
| --- | --- | --- |
| `escribir` | Sí | ext4 completa lo pendiente, y montar para escribir cambia además datos propios del sistema de archivos |
| `ro` | Sí | `ro` frena a los programas. ext4 completa lo pendiente, porque el dispositivo lo deja |
| `noload` | No | El dispositivo no deja escribir a nadie, y con `noload` ext4 no intenta completar |
| `directo` | No | No llegó a montar: ext4 necesitaba escribir y no pudo |

Es lo que pasó en `ejemplo/montajes.txt`, y coincide con la [guía de ext4](https://docs.kernel.org/admin-guide/ext4.html) y con el código de ext4 y de `mount`. Que `directo` no haya montado es lo que pasó con ese kernel: no alcanza para afirmarlo de todos. El número de `/dev/loop` y los segundos que `dmesg` muestra entre corchetes cambian en cada máquina. Si tu Debian 13 mostró otra cosa, anotá las versiones, con `uname -r` y `mount --version`: vale lo que viste.

**El error de `directo`.** `mount` dice que no puede montar el dispositivo en solo lectura (`cannot mount … read-only`). El renglón que explica por qué lo escribe el kernel:

```text
write access unavailable, cannot proceed (try mounting with noload)
```

Quiere decir: no puedo escribir, no puedo seguir, probá con `noload`. Es la protección funcionando.

**Completar sin montar.** `ejemplo/completar.txt` completa el journal de una copia con `e2fsck`, el programa que revisa discos ext4, sin montarla:

```text
$ e2fsck -y -E journal_only trabajo/completa.img
e2fsck 1.47.2 (1-Jan-2025)
grilla: recovering journal
```

Antes no estaba `ultimo-cambio.txt` y después sí. El hash cambió, y los bytes distintos son 90. Muestra que completar es escribir. Qué hace `mount` se ve en `ejemplo/montajes.txt`.

- **El archivo que aparece y desaparece** es `programacion/ultimo-cambio.txt`. Cuando se cortó la corriente, su texto ya estaba en el disco, pero el cambio en la carpeta seguía solo en el journal.
- **Para mirar `copia.img`** conviene un dispositivo de solo lectura con `ro,noload`. Se pierde ese último cambio. Para verlo, se completa el journal en una copia descartable, y se anota que esa ya no es igual al original.

## 5. Lo que no trae una copia de archivos

```text
$ grep -a -o 'TOTORAL-[A-Z]*' trabajo/copia.img | sort | uniq -c
      1 TOTORAL-BORRADA
      1 TOTORAL-EQUIPO
      7 TOTORAL-GRILLA
      1 TOTORAL-PENDIENTE
$ grep -r -h -o 'TOTORAL-[A-Z]*' trabajo/archivos | sort | uniq -c
      1 TOTORAL-EQUIPO
      7 TOTORAL-GRILLA
```

- **`TOTORAL-BORRADA`** es de un archivo que se borró. Su texto sigue en espacio libre, sin nombre en ninguna carpeta.
- **`TOTORAL-PENDIENTE`** es de `ultimo-cambio.txt`. Falta por otro motivo: su lugar en la carpeta estaba sin completar.
- **En el resto** puede haber otros textos borrados, el journal y los datos propios del sistema de archivos, como la fecha en que cambió cada entrada. También hay mucho espacio en cero.
- **Que la marca esté no dice** quién borró ese archivo, cuándo ni por qué. Tampoco que se pueda recuperar entero.

## 6. Una copia que no coincide

```text
$ cmp -l trabajo/copia.img trabajo/otra.img
 5435437  60  61
14553238   0 227
14555914   0 123
14556316   0  47
14556472   0   4
```

`ejemplo/diferencias.txt` muestra qué hay en la primera y en la última:

```text
posición 5435437: bloque 1327
lo usa      /programacion/domingo.txt
copia.img   «20:00 Tangos del domingo»
otra.img    «21:00 Tangos del domingo»
posición 14556472: bloque 3553
lo usa      ningún archivo: el bloque está libre
copia.img   el byte vale 0
otra.img    el byte vale 4
```

ext4 ordena este disco en **bloques** de 4096 bytes. `cmp` muestra los valores en base 8 y `disco.py`, en base 10: con números chicos, como el 4, coinciden.

`trabajo/diferencias.txt` puede quedar así:

```text
bytes_distintos: 5
primera_posicion: 5435437
ultima_posicion: 14556472
se_puede_afirmar: otra.img no es una copia fiel. Difiere en cinco bytes, y uno cambia la hora del domingo.
no_se_puede_afirmar: quién cambió esos bytes, cuándo, ni si fue a propósito.
```

Sabemos que la infiel es `otra.img`, y no `copia.img`, porque el hash de `copia.img` es el del original. Con las dos copias solas y sin esa referencia, no se sabría.

El hash del original da `7f36a27e…` también al final.

## 7. Tres imágenes en un cajón

1. **Con A.** Su hash de hoy es el que la ficha anotó el día de la copia, así que tiene el mismo contenido que el original de ese día. No saber quién la guardó importa para la custodia, y hay que anotarlo, pero no cambia los bytes. Lo que sí hay que mirar es que la ficha no haya estado al alcance de quien tuvo las imágenes: si alguien pudo cambiar las dos cosas, coincidir no alcanza. Primero se hace otra copia de A.
2. **Puede ser el journal.** Al equipo se le cortó la corriente; al montar B con `ro` sobre un dispositivo que permite escribir, ext4 pudo completar lo pendiente. Para probarlo: se hace una copia de A, se la monta igual y se la compara con A, usando `cmp -l`. Después se compara B con A. Si las diferencias caen casi en los mismos lugares, la explicación se sostiene. **No hay que esperar que esa copia dé el hash de B:** al completar, el sistema puede anotar también la hora.
3. **Que no.** C no es una copia fiel. Que el byte esté en espacio libre no la arregla: ahí puede haber restos de algo borrado, y no se sabe por qué cambió. Además no hace falta: está A.
4. Valen dos o tres como estas: que estaba intacto antes de copiarlo; cómo está hoy; quién lo usó; que lo que dicen sus archivos es verdad.

## La fila que faltaba en la segunda lectura

**Porque el dispositivo no deja escribir a nadie.** En la pantalla se ve un error, como en `ejemplo/montajes.txt`: ext4 necesita completar lo pendiente, no puede y se niega a montar. No se ve ningún archivo hasta agregar `noload`.
