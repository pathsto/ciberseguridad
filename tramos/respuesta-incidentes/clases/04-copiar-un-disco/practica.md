# El disco de la grilla (175 min)

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: todo queda guardado en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una tuya, con Debian 13 y una cuenta que pueda usar `sudo`. Es la que conviene. Toda la práctica corre **adentro** de la máquina virtual. Montar pide ser root, la cuenta que puede todo: no lo hagas en un equipo del trabajo ni en uno que use otra persona.
- **Con salidas guardadas:** en tu computadora, con Python 3.9 o posterior. Trabajás con el disco de una corrida de ejemplo y sus salidas, que están en `ejemplo/`. Son reales, de un Ubuntu 26.04. **Los cuatro montajes son de otra corrida**, con el mismo disco: se hicieron en el CI de GitHub, el servicio que prueba los laboratorios, en un contenedor Debian 13 y no en un Debian 13 completo.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** En la Radio Comunitaria Totoral, a la computadora `grilla`, que arma la programación, se le cortó la corriente mientras alguien la investigaba. Marta Quiroga, que dirige la radio, quiere saber qué quedó en el disco. Iván Sosa, que se ocupa de los sistemas, te da el disco y te pide dos cosas: una copia para trabajar, y poder mostrar que el original no cambió.

El disco es un archivo de 16 MB, `original.img`. **No lo montes ni lo abras nunca.** Al final de la clase su hash tiene que ser el del comienzo.

## 1. Leer en inglés qué se cuida (25 min)

1. En la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, leé los §§4.2.1 y 4.2.2, de la página 4-6 a la 4-9. Son los números impresos al pie.
2. En [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html), leé la opción `-r, --read-only`.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué trae una imagen que no trae una copia archivo por archivo?
   - ¿En qué tres momentos pide el NIST calcular el hash?
   - ¿Qué hace un bloqueador de escritura?
   - Según el manual, ¿qué puede hacer ext4 aunque lo montes con `-r`? ¿Qué dos salidas propone?
   - ¿Qué dos cosas de estas páginas del NIST envejecieron? Es una guía de 2006.

Si una página no abre, seguí con la otra y anotá cuál faltó.

## 2. Recibir el disco (15 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. **Con máquina virtual**, hacelo ahí adentro. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/04-copiar-un-disco
   ```

2. Creá el disco. **Con máquina virtual:**

   ```sh
   python3 disco.py crear
   ```

   **Con salidas guardadas**, en lugar de eso:

   ```sh
   python3 disco.py ejemplo
   ```

   En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
3. Mirá qué hay con `ls -l trabajo`. El original tiene permiso solo de lectura. ¿Contra quién protege eso, y contra quién no? Anotá tu respuesta: la vas a revisar en la parte 4.

## 3. Copiar y mostrar que nada cambió (30 min)

1. **Antes de correr nada**, escribí cuáles de los tres hashes esperás que sean iguales, y qué querría decir cada diferencia.
2. **Con máquina virtual**, corré de a uno y mirá cada salida:

   ```sh
   date -u +%FT%TZ
   sha256sum trabajo/original.img
   dd if=trabajo/original.img of=trabajo/copia.img bs=1M
   date -u +%FT%TZ
   sha256sum trabajo/copia.img
   cmp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/original.img
   dd --version | head -n 1
   ```

   - `date -u +%FT%TZ` da la hora en UTC.
   - `sha256sum` calcula el hash SHA-256.
   - `dd` copia byte por byte: `if=` es de dónde lee, `of=` dónde escribe y `bs=1M` hace que vaya de a 1 MB. **Leé el comando dos veces antes de apretar Enter.**
   - `cmp` compara los dos archivos byte por byte. Si son iguales, no muestra nada.

   **Con salidas guardadas:** leé `ejemplo/copia.txt`. La copia ya está en `trabajo/copia.img`. Calculá vos los hashes de los dos archivos, con `python3 disco.py hash trabajo/copia.img` y lo mismo con el original.
3. Completá `trabajo/ficha.txt` con un editor de texto. Va cada dato después de los dos puntos. Las horas, en UTC, como `2027-03-02T13:05:00Z`. Los hashes, enteros. En `quien` va quien hizo la copia; con salidas guardadas, poné «corrida de ejemplo».
4. **Predecí** qué va a decir el verificador, y comprobá:

   ```sh
   python3 revisar.py ficha
   ```

5. Escribí en papel o en un archivo la entrada de bitácora de esta copia, con las nueve columnas de la tercera lectura.

## 4. Cuatro maneras de montar (45 min)

Vas a montar cuatro copias descartables. **Nunca `copia.img` ni `original.img`.**

| Copia | El dispositivo | Cómo se monta |
| --- | --- | --- |
| `escribir.img` | Permite escribir | Para escribir |
| `ro.img` | Permite escribir | Con `ro` |
| `noload.img` | De solo lectura | Con `ro,noload` |
| `directo.img` | Lo prepara `mount` | Con `ro`, dándole el archivo |

1. **Predecí.** Abrí `trabajo/montajes.csv` y, en cada renglón, completá `predigo_cambio` con `sí` o `no`: ¿cambia el hash de esa copia? En `motivo` va el porqué; si lleva una coma, va entre comillas dobles. Dejá `cambio` vacío. Después:

   ```sh
   python3 revisar.py predicciones
   ```

   Guarda una copia de tus predicciones. No te dice si acertaste.
2. **Con máquina virtual**, creá la carpeta donde se van a ver los archivos:

   ```sh
   mkdir trabajo/montaje
   ```

3. **Para escribir.** Corré de a un renglón:

   ```sh
   cp trabajo/copia.img trabajo/escribir.img
   disp=$(sudo losetup --find --show trabajo/escribir.img)
   echo "$disp"
   sudo mount "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/escribir.img
   ```

   - `losetup --find --show` prepara un dispositivo loop libre y muestra su nombre. `disp=$(…)` lo guarda para usarlo después.
   - `mount` muestra lo que hay en el dispositivo dentro de `trabajo/montaje`, y `umount` lo desmonta.
   - `losetup --detach` suelta el dispositivo. Hacelo siempre, también si algo falló en el medio.
4. **Con `ro`.** Además del nombre de la copia, cambia solo la opción de `mount`:

   ```sh
   cp trabajo/copia.img trabajo/ro.img
   disp=$(sudo losetup --find --show trabajo/ro.img)
   echo "$disp"
   sudo mount -o ro "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/ro.img
   ```

5. **Con `ro,noload`, sobre un dispositivo de solo lectura.** `--read-only` es lo mismo que `-r`:

   ```sh
   cp trabajo/copia.img trabajo/noload.img
   disp=$(sudo losetup --read-only --find --show trabajo/noload.img)
   echo "$disp"
   sudo mount -o ro,noload "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/noload.img
   ```

6. **El archivo directo, con `ro`.** Acá `mount` prepara el dispositivo por su cuenta y, como pediste `ro`, lo prepara de solo lectura. **En la corrida guardada falló.** Mirá qué pasa en la tuya:

   ```sh
   cp trabajo/copia.img trabajo/directo.img
   sudo mount -o ro trabajo/directo.img trabajo/montaje
   sudo dmesg | tail -n 5
   sha256sum trabajo/directo.img
   ```

   `dmesg` muestra los mensajes del kernel, la parte de Linux que maneja los discos. Copiá el renglón que explica por qué no montó. Si montó, desmontá con `sudo umount trabajo/montaje` y mirá el README.

   **Con salidas guardadas**, en lugar de los pasos 2 a 6: leé `ejemplo/montajes.txt` y `ejemplo/completar.txt`. Las dos son corridas reales. La primera monta las cuatro copias; el número de `/dev/loop` y los segundos que `dmesg` muestra entre corchetes cambian en cada máquina. La segunda completa el journal de una copia sin montarla.
7. Completá la columna `cambio` con `sí` o `no`, y comprobá:

   ```sh
   python3 revisar.py montajes
   ```

   `FALLA` hay que arreglarlo. `mirá` marca una predicción distinta de lo que pasó: no es un error de la entrega. Escribí qué la explica.
8. Contestá:
   - ¿Qué archivo aparece en unas formas y en otras no? ¿Por qué?
   - ¿Qué forma elegirías para mirar `copia.img`, y qué te perderías con ella?
   - Volvé a tu respuesta de la parte 2 sobre los permisos. ¿La cambiarías?

## 5. Lo que no trae una copia de archivos (20 min)

1. **Predecí.** Vas a copiar las dos carpetas que se ven. Escribí tres cosas que van a estar en la imagen y no en esa copia.
2. **Con máquina virtual:**

   ```sh
   mkdir trabajo/archivos
   disp=$(sudo losetup --read-only --find --show trabajo/noload.img)
   sudo mount -o ro,noload "$disp" trabajo/montaje
   cp -a trabajo/montaje/programacion trabajo/montaje/notas trabajo/archivos/
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   ls -R trabajo/archivos
   ```

   `cp -a` copia carpetas enteras y conserva permisos y fechas de contenido.
3. Cada texto de este disco empieza con una marca, `TOTORAL-` y una palabra. Contalas en los dos lados:

   ```sh
   grep -a -o 'TOTORAL-[A-Z]*' trabajo/copia.img | sort | uniq -c
   grep -r -h -o 'TOTORAL-[A-Z]*' trabajo/archivos | sort | uniq -c
   ```

   `grep -a` busca en la imagen como si fuera texto y `-o` muestra solo la marca. `sort | uniq -c` cuenta cuántas hay de cada una.

   **Con salidas guardadas**, en lugar de los pasos 2 y 3: leé `ejemplo/archivos.txt`. Ahí los archivos se sacaron con otra herramienta, sin montar la imagen.
4. Contestá:
   - ¿Qué dos marcas faltan en la segunda lista? ¿Por qué falta cada una?
   - La imagen ocupa 16 MB y los archivos, unos pocos KB. ¿Qué hay en el resto que podría importar?
   - ¿Qué **no** permite afirmar que una marca esté en la imagen?

## 6. Una copia que no coincide (25 min)

1. Alguien trae `otra.img` y dice que es otra copia del mismo disco. **Con máquina virtual**, creala:

   ```sh
   python3 disco.py otra
   ```

   **Con salidas guardadas**, ya está en `trabajo/`, y lo que sigue está corrido en `ejemplo/diferencias.txt`.
2. Compará:

   ```sh
   sha256sum trabajo/otra.img
   cmp -l trabajo/copia.img trabajo/otra.img
   cmp -l trabajo/copia.img trabajo/otra.img | wc -l
   ```

   `wc -l` cuenta renglones. Hay uno por cada byte distinto.
3. **Predecí:** ¿los bytes distintos están en un archivo, o en espacio que nadie usa? Después preguntalo para la primera posición y para la última. Va el número de la primera columna de `cmp -l` en lugar de `POSICION`:

   ```text
   python3 disco.py donde POSICION
   ```

4. Completá `trabajo/diferencias.txt`: cuántos bytes difieren, la primera posición y la última, **como las muestra `cmp -l`**, que cuenta desde 1. En `se_puede_afirmar` y `no_se_puede_afirmar` va una frase tuya en cada uno. Comprobá:

   ```sh
   python3 revisar.py diferencias
   ```

5. Calculá por última vez el hash del original y comparalo con el de tu ficha. Después corré todo junto:

   ```sh
   python3 revisar.py
   ```

## 7. Tres imágenes en un cajón (15 min)

En papel y **sin ayuda**. Caso ficticio.

En una cooperativa eléctrica hay tres imágenes de un mismo disco. El disco original se perdió en una mudanza. Queda la ficha, escrita el día de la copia: el hash del original, antes y después de copiarlo, termina en `…9d3b`, y la primera imagen dio lo mismo. Los hashes van recortados; se compararon enteros. Hoy se calculan los de las tres:

| Imagen | Hash de hoy | Lo que se cuenta |
| --- | --- | --- |
| A | `…9d3b` | Nadie sabe quién la guardó ni cuándo |
| B | `…40ce` | Rosaura la montó una vez con `ro` y no abrió nada |
| C | `…e172` | Difiere de A en un solo byte, en espacio libre |

Al equipo se le había cortado la corriente.

1. ¿Con cuál se puede trabajar, y por qué? ¿Importa que no se sepa quién la guardó?
2. Escribí una explicación posible para B que no suponga mala intención, y cómo la probarías sin tocar B.
3. Alguien propone usar C, «porque ese byte no está en ningún archivo». ¿Qué le contestás?
4. ¿Qué no se puede afirmar del disco original, ni con las tres imágenes?

Guardá las cuatro respuestas antes de abrir la solución.
