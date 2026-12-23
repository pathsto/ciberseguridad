# Tres preguntas con evidencia

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, `man` y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** la tuya, con Debian 13. Hacés todo con tu usuario, sin cambiar archivos del sistema. `sudo` aparece solo para actualizar.
- **Sin máquina virtual:** escribís los mismos comandos y las mismas predicciones, y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. **Si un paso falla**, no sigas con el que viene: anotá el comando y el mensaje, y mirá «Si algo falla» en el README del laboratorio. Si no sale en 15 minutos, usá la salida guardada de ese paso y seguí.

## 1. Preparar y leer (25 min)

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) en la máquina virtual, descomprimilo y entrá con `cd` en `tramos/seguridad-sistemas/labs/09-que-version-corre`. Quedate en esa carpeta hasta el final.
2. Corré `bash preparar.sh`. Crea `trabajo/`, con ocho casos para la parte 4.
3. Poné la máquina al día con `sudo apt update` y `sudo apt upgrade`. Si tu cuenta no puede usar `sudo`, abrí aparte una terminal de root con `su -` para esos dos. Si no querés actualizar ahora, corré solo el primero: la práctica sirve igual, y tus respuestas pueden ser otras.
4. Leé [§6.6 de El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.package-authentication.html), hasta el recuadro sobre claves confiables. Contestá:
   - ¿Qué archivo está firmado y qué trae adentro?
   - ¿Qué dice el manual sobre la firma de los paquetes binarios?
   - Es la edición para Debian 11. En Debian 13 las claves de Debian están también en `/usr/share/keyrings/`, que es la carpeta que vas a usar: buscá ahí `debian-archive-keyring.gpg` con `ls /usr/share/keyrings/`.
5. En las [preguntas frecuentes de seguridad de Debian](https://www.debian.org/security/faq.es.html), leé «¿Por qué se molestan en tocar una versión tan antigua de ese paquete?» y la que sigue, sobre el número de versión. ¿Qué dos maneras da para saber si tu versión es segura?

**Para retomar:** guardá tus cinco respuestas.

## 2. ¿De dónde viene? (35 min)

Vas a trabajar con `sudo`, el programa. Si no lo tenés instalado, usá `bash` en su lugar en esta parte.

1. Mirá qué versión tenés y quién la ofrece:

   ```sh
   apt-cache policy sudo
   ```

   `Candidate` (`Candidato`, si tu sistema está en español) es la versión que `apt` bajaría ahora. Buscá ese número en la lista de abajo. En la línea que le sigue, después de la dirección, está la **rama**: `trixie-security/main` o `trixie/main`. Guardala en una variable, sin el `/main`. Si es la otra, cambiala. La instalada es la marcada con `***`: si no actualizaste, puede ser otra, y es la que vas a usar en la parte 3.

   ```sh
   rama=trixie-security
   ```

2. `apt` guarda los índices que bajó en `/var/lib/apt/lists`. Copiá el de esa rama. El `*` reemplaza el comienzo del nombre, que es la dirección del espejo:

   ```sh
   cp /var/lib/apt/lists/*_dists_${rama}_InRelease trabajo/indice/InRelease
   head -n 12 trabajo/indice/InRelease
   ```

3. **La predicción.** Vas a comprobar la firma de tres archivos. Escribí para cada uno si va a verificar y por qué:

   | Archivo | Qué tiene | ¿Verifica? ¿Por qué? |
   | --- | --- | --- |
   | `InRelease` | El índice, sin tocar | |
   | `alterado` | Una letra cambiada en una línea firmada | |
   | `agregado` | Una línea nueva antes de la primera marca | |

4. Comprobá el primero:

   ```sh
   sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado --cleartext trabajo/indice/InRelease; echo "salida: $?"
   ```

   | Parte | Qué hace |
   | --- | --- |
   | `--keyring` | Con qué claves públicas se compara: las de Debian |
   | `--output` | Dónde deja el texto firmado, sin las marcas ni lo de afuera |
   | `--cleartext` | El archivo a comprobar, con el texto y la firma juntos |
   | `echo "salida: $?"` | Muestra el código de salida: 0 es que verificó |

   Las líneas largas son las huellas de las claves que firmaron.
5. Armá los otros dos. `sed` copia el archivo cambiando una letra, y `diff` muestra la diferencia:

   ```sh
   sed 's/^Label: Debian/Label: Debiam/' trabajo/indice/InRelease > trabajo/indice/alterado
   diff trabajo/indice/InRelease trabajo/indice/alterado
   { echo 'Label: Otra cosa'; cat trabajo/indice/InRelease; } > trabajo/indice/agregado
   ```

6. Repetí el comando del punto 4 con cada uno. Cambiá los dos nombres: `alterado` con `--output trabajo/indice/firmado-2`, y `agregado` con `--output trabajo/indice/firmado-3`. Compará con tu tabla.
7. Mirá qué quedó en los archivos de salida. Una de las dos respuestas sorprende:

   ```sh
   grep '^Label' trabajo/indice/firmado-2
   grep '^Label' trabajo/indice/firmado-3
   ```

   ¿Alcanza con que el archivo de salida exista para usarlo? ¿Qué hay que mirar antes?
8. Corré `bash check.sh firma`.
9. **Seguí la cadena hasta el paquete.** Falta ir del índice a la lista `Packages` y de ahí al `.deb`. `arq` guarda la arquitectura de tu máquina, por ejemplo `amd64`:

   ```sh
   arq=$(dpkg --print-architecture)
   sha256sum /var/lib/apt/lists/*_dists_${rama}_main_binary-${arq}_Packages
   grep " main/binary-${arq}/Packages$" trabajo/indice/firmado
   apt-get download sudo
   sha256sum sudo_*.deb
   apt-cache show --no-all-versions sudo | grep -E '^(Version|Filename|SHA256):'
   ```

   `apt-get download` baja el paquete a esta carpeta y no lo instala. ¿Qué dos pares de hashes tienen que coincidir? ¿Cuál de los comandos usa un archivo que ya pasó la comprobación de la firma? Si `grep` muestra dos líneas para la lista, la del hash corto es de un algoritmo viejo: compará la larga.
10. Borrá el paquete bajado con `rm sudo_*.deb`.

Sin máquina virtual: **salidas A**, para los puntos 1 a 7, y **salidas B**, para el 9.

**Para retomar:** guardá la tabla y los dos pares de hashes. Las variables `rama` y `arq` se pierden al cerrar la terminal; después de esta parte no las necesitás.

## 3. ¿Trae el arreglo? (40 min)

1. Mirá la versión del paquete y la de su fuente:

   ```sh
   dpkg-query -W -f '${Package} ${Version} | ${source:Package} ${source:Version}\n' sudo login sqv
   ```

   `-W` consulta lo instalado y `-f` dice qué mostrar. Van con comillas simples para que la terminal no toque los `$`. ¿En cuál de los tres la versión del paquete no sirve para comparar con el rastreador?
2. **Tres fallos y cuatro equipos.** Usá la copia fechada de abajo. Completá la tabla a mano, con sí o no: ¿el fallo alcanza a ese equipo? Anotá qué fila usaste.

   | Equipo | `sudo` instalado | CVE-2025-32463 | CVE-2026-155918 | CVE-2026-96512 |
   | --- | --- | --- | --- | --- |
   | A, Debian 13 (`trixie`) | `1.9.16p2-3+deb13u5` | | | |
   | B, Debian 13 (`trixie`) | `1.9.16p2-3+deb13u9` | | | |
   | C, Debian de prueba (`forky`) | `1.9.17p2-13` | | | |
   | D, Debian 12 (`bookworm`) | `1.9.13p3-1+deb12u4` | | | |

   **Copia fechada: tabla de arreglos del rastreador, 23 de diciembre de 2026.** Son los datos de las páginas de [CVE-2025-32463](https://security-tracker.debian.org/tracker/CVE-2025-32463), [CVE-2026-155918](https://security-tracker.debian.org/tracker/CVE-2026-155918) y [CVE-2026-96512](https://security-tracker.debian.org/tracker/CVE-2026-96512), solo con las versiones de Debian que hacen falta acá:

   | CVE | De qué se trata | `bookworm` | `trixie` | `(unstable)` |
   | --- | --- | --- | --- | --- |
   | CVE-2025-32463 | La opción de cambiar de carpeta raíz permitía llegar a administrador. «Antes de la 1.9.17p1» | `(not affected)` | sin fila | `1.9.16p2-3` |
   | CVE-2026-155918 | Se podían perder ajustes que `sudo` lee de un servicio llamado SSSD. «De la 1.8.6 a la 1.9.17p2» | sin fila | `1.9.16p2-3+deb13u8` | `(unfixed)` |
   | CVE-2026-96512 | Una regla con vencimiento podía seguir valiendo unas horas de más | sin fila | `1.9.16p2-3+deb13u5` | `1.9.17p2-9` |

3. Comprobá con `dpkg` las casillas donde comparaste dos números. Por ejemplo, el equipo A con CVE-2026-155918:

   ```sh
   dpkg --compare-versions 1.9.16p2-3+deb13u5 lt 1.9.16p2-3+deb13u8; echo "salida: $?"
   ```

   Antes de cada uno, escribí la pregunta con palabras y qué código esperás.
4. ¿Qué equipo tiene el número más alto? ¿Es el que está mejor?
5. **Tu máquina.** Compará tu versión de `sudo` con la fila que corresponde de CVE-2026-155918. Escribí la conclusión en una frase, con la evidencia. Si no tenés `sudo` instalado, hacelo con el equipo B.
6. **Un paquete elegido por vos.** Elegí uno instalado, por ejemplo `openssl`, `libc6` o `curl`, y buscá su fuente con el comando del punto 1. Abrí `https://security-tracker.debian.org/tracker/source-package/` seguido de ese nombre. Elegí un CVE de la lista, abrí su página y decidí si alcanza a tu versión. Anotá la fecha, la fila que usaste y la comparación. Si la lista no tiene ninguno, elegí otro paquete.

   Sin conexión o sin máquina virtual, hacelo con esta copia de `xz-utils` del 23 de diciembre de 2026. La versión instalada es la `5.8.1-1+deb13u2`, en `trixie`:

   | CVE | `bookworm` | `trixie` | `(unstable)` |
   | --- | --- | --- | --- |
   | [CVE-2026-34743](https://security-tracker.debian.org/tracker/CVE-2026-34743), «antes de la 5.8.3» | `5.4.1-1+deb12u1` | `5.8.1-1+deb13u1` | `5.8.3-1` |
   | [CVE-2024-3094](https://security-tracker.debian.org/tracker/CVE-2024-3094), el código malicioso de la lectura 1 | `(not affected)` | sin fila | `5.6.1+really5.4.5-1` |

   En la segunda, ¿qué quiere decir que el arreglo se llame `5.6.1+really5.4.5`?

Sin máquina virtual: **salidas C**, para los puntos 1 y 3. Para el 5, usá la versión de esa salida.

**Para retomar:** guardá la tabla completa y tus dos conclusiones.

## 4. Ocho equipos (25 min)

Caso ficticio. La cooperativa tiene ocho equipos. Los programas y los fallos son inventados; las reglas son las de verdad.

1. Abrí `trabajo/casos.txt`. Para cada caso escribí en papel qué fila vale, qué dos números comparás y tu respuesta: ¿el fallo alcanza a la versión instalada?
2. Escribí `si` o `no` después de los dos puntos en `trabajo/respuestas.txt`, por ejemplo con `nano trabajo/respuestas.txt`.
3. **La predicción.** Anotá en cuáles tenés dudas. Recién ahora usá `dpkg --compare-versions` en esos.
4. Corré `bash check.sh versiones`. Si nombra un caso, no cambies la respuesta y listo: buscá qué paso falló, si la fila o la comparación.

Sin máquina virtual: usá los ocho casos de las **salidas F** y contestalos en papel. La solución los trae resueltos.

**Para retomar:** guardá los casos en los que fallaste, con el motivo.

## 5. ¿Es lo que corre? (35 min)

`balanza` hace de servicio de la cooperativa: un programa que queda andando. Es una copia de `sleep`, que no hace nada durante los segundos que le digas.

1. Copiala y arrancala. El `&` la deja corriendo y te devuelve la terminal, y `$!` es el número del último proceso que arrancaste así:

   ```sh
   cp /usr/bin/sleep trabajo/programa/balanza
   trabajo/programa/balanza 100000 &
   pid=$!
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

2. Prepará la «versión nueva»: es el mismo programa con un renglón agregado al final. No cambia lo que hace; alcanza para que su hash sea otro.

   ```sh
   cp /usr/bin/sleep trabajo/programa/balanza.nueva
   echo 'version 2' >> trabajo/programa/balanza.nueva
   ```

3. **La predicción.** Vas a poner la nueva en el lugar de la vieja con `mv`. Escribí qué van a mostrar después `ls -l /proc/$pid/exe` y los dos hashes. ¿Van a ser iguales?
4. Comprobalo:

   ```sh
   mv trabajo/programa/balanza.nueva trabajo/programa/balanza
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

   ¿Cuál de los dos hashes es el de la versión que está atendiendo?
5. Reiniciala y volvé a mirar. ¿Qué cambió además del hash?

   ```sh
   kill $pid
   trabajo/programa/balanza 100000 &
   pid=$!
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

6. Corré `bash check.sh proceso`.
7. **Ahora, una biblioteca.** `balanza` usa `libc`, como casi todos los programas. Le vas a dar una copia propia. `ldd` dice dónde está la del sistema, `awk` se queda con la ruta, y `LD_LIBRARY_PATH` le pide al programa que busque primero en tu carpeta:

   ```sh
   cp "$(ldd /usr/bin/sleep | awk '/libc\.so/ {print $3}')" trabajo/programa/libc.so.6
   kill $pid
   LD_LIBRARY_PATH=$PWD/trabajo/programa trabajo/programa/balanza 100000 &
   pid=$!
   grep -m1 'libc\.so' /proc/$pid/maps
   ```

8. **La predicción.** Reemplazás la biblioteca y no tocás el programa. ¿Qué va a decir `exe`? ¿Y `maps`?

   ```sh
   cp trabajo/programa/libc.so.6 trabajo/programa/libc.nueva
   mv trabajo/programa/libc.nueva trabajo/programa/libc.so.6
   ls -l /proc/$pid/exe
   grep -m1 'libc\.so' /proc/$pid/maps
   ```

   Corré `bash check.sh proceso`. Después reiniciala con los comandos del punto 7, sin el `cp`, y corrélo otra vez.
9. **¿Pasa con `apt` de verdad?** Mirá las **salidas E**, en las dos vías. Se obtuvieron dejando `sleep` andando mientras `apt` reinstalaba dos paquetes. ¿Qué dos archivos viejos siguen en uso? ¿Qué habría que hacer si fuera un servicio?
10. Cerrá la balanza con `kill $pid`.

Sin máquina virtual: **salidas D**.

**Para retomar:** guardá las salidas de antes y de después. Con esto tenés las tres respuestas: escribí cada una con su evidencia. Al terminar la clase, borrá la carpeta `trabajo`.

## 6. Las reservas del aeroclub (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un aeroclub toma las reservas de sus planeadores en un equipo con Debian 13. Dos servicios, `reservas` y `meteo`, usan la biblioteca `libplaneo` y la cargan al arrancar. El miércoles 2 de diciembre sale un CVE de esa biblioteca. El jueves 3, a las 10:00, alguien junta estas constancias:

| | Constancia |
| --- | --- |
| A | Tabla de arreglos del rastreador: `bookworm 1.2.9-1+deb12u4`, `trixie 1.4.2-2+deb13u10`, `(unstable) 1.6.0-1`. El proyecto original dice «corregido en la 1.6.0» |
| B | `dpkg-query`: fuente `libplaneo 1.4.2-2+deb13u10` |
| C | Registro de `apt`: el miércoles, de 22:10:05 a 22:10:25, pasó de `1.4.2-2+deb13u9` a `1.4.2-2+deb13u10`, sin errores |
| D | `reservas` arrancó el lunes 30 de noviembre a las 8:00 y no se reinició. Su `exe` muestra `/usr/bin/reservas`. Nadie guardó su `maps` |
| E | `meteo` arrancó el miércoles a las 22:10:40. Ni su `exe` ni su `maps` muestran `(deleted)` |
| F | La máquina no se reinicia desde octubre |

Este es el informe que circula:

1. «La 1.4.2 es anterior a la 1.6.0: la biblioteca instalada sigue con el fallo.»
2. «`reservas` está cubierto: su programa no dice `(deleted)`.»
3. «`meteo` ya usa la biblioteca con el arreglo.»
4. «Nadie aprovechó el fallo contra `reservas`.»
5. «El arreglo no vale en ningún servicio hasta reiniciar la máquina.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- las tres respuestas, para `reservas`: de dónde viene, si trae el arreglo y si es lo que corre. Si falta evidencia para alguna, decí cuál;
- qué harías, con el comando, y qué salida esperás después;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales del laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 dentro de un contenedor de Debian 13, con su `apt`, su `sqv` y sus claves. En las rutas, la carpeta temporal se reemplazó por `/home/vos/09-que-version-corre`. Las líneas de `check.sh` van sin el comando.

**Salidas A.** La firma:

```text
$ apt-cache policy sudo
sudo:
  Installed: 1.9.16p2-3+deb13u9
  Candidate: 1.9.16p2-3+deb13u9
  Version table:
 *** 1.9.16p2-3+deb13u9 500
        500 http://deb.debian.org/debian-security trixie-security/main amd64 Packages
        100 /var/lib/dpkg/status
     1.9.16p2-3+deb13u5 500
        500 http://deb.debian.org/debian trixie/main amd64 Packages
$ head -n 12 trabajo/indice/InRelease
-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA256

Origin: Debian
Label: Debian-Security
Suite: stable-security
Version: 13
Codename: trixie-security
Date: Wed, 23 Dec 2026 17:04:23 UTC
Valid-Until: Wed, 30 Dec 2026 17:04:23 UTC
Acquire-By-Hash: yes
Architectures: amd64 arm64 armel armhf i386 ppc64el riscv64 s390x
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado --cleartext trabajo/indice/InRelease; echo "salida: $?"
05AB90340C0C5E797F44A8C8254CF3B5AEC0A8F0
5E04A1E3223A19A20706E20F9904613D4CCE68C6
salida: 0
$ sed 's/^Label: Debian/Label: Debiam/' trabajo/indice/InRelease > trabajo/indice/alterado
$ diff trabajo/indice/InRelease trabajo/indice/alterado
5c5
< Label: Debian-Security
---
> Label: Debiam-Security
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado-2 --cleartext trabajo/indice/alterado; echo "salida: $?"
Verifying signature:
           Message has been manipulated
Verifying signature:
           Message has been manipulated
salida: 1
$ { echo 'Label: Otra cosa'; cat trabajo/indice/InRelease; } > trabajo/indice/agregado
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado-3 --cleartext trabajo/indice/agregado; echo "salida: $?"
05AB90340C0C5E797F44A8C8254CF3B5AEC0A8F0
5E04A1E3223A19A20706E20F9904613D4CCE68C6
salida: 0
$ grep '^Label' trabajo/indice/firmado-2
Label: Debiam-Security
$ grep '^Label' trabajo/indice/firmado-3
Label: Debian-Security
```

**Salidas B.** La cadena de hashes. El paquete ya estaba bajado:

```text
$ dpkg --print-architecture
amd64
$ sha256sum /var/lib/apt/lists/deb.debian.org_debian-security_dists_trixie-security_main_binary-amd64_Packages
f38618451b33f2e51cae52412a7bfda2766f15fbedff79ff635813ca84c7075e  /var/lib/apt/lists/deb.debian.org_debian-security_dists_trixie-security_main_binary-amd64_Packages
$ grep ' main/binary-amd64/Packages$' trabajo/indice/firmado
 f38618451b33f2e51cae52412a7bfda2766f15fbedff79ff635813ca84c7075e  2265152 main/binary-amd64/Packages
$ ls sudo_*.deb
sudo_1.9.16p2-3+deb13u9_amd64.deb
$ sha256sum sudo_*.deb
890f4df01c8d753988a4a11a950a34f7e8537e5406605b5451f6293efa4f94af  sudo_1.9.16p2-3+deb13u9_amd64.deb
$ apt-cache show --no-all-versions sudo | grep -E '^(Version|Filename|SHA256):'
Version: 1.9.16p2-3+deb13u9
Filename: pool/updates/main/s/sudo/sudo_1.9.16p2-3+deb13u9_amd64.deb
SHA256: 890f4df01c8d753988a4a11a950a34f7e8537e5406605b5451f6293efa4f94af
```

**Salidas C.** La versión:

```text
$ dpkg-query -W -f '${Package} ${Version} | ${source:Package} ${source:Version}\n' sudo login sqv
login 1:4.16.0-2+really2.41.5-0+deb13u1 | util-linux 2.41.5-0+deb13u1
sqv 1.3.0-3+b2 | rust-sequoia-sqv 1.3.0-3
sudo 1.9.16p2-3+deb13u9 | sudo 1.9.16p2-3+deb13u9
$ dpkg --compare-versions "$(dpkg-query -W -f '${source:Version}' sudo)" ge 1.9.16p2-3+deb13u8; echo "salida: $?"
salida: 0
```

**Salidas D.** `balanza`, en el orden de la parte 5. `$pid` se reemplaza por el número en la respuesta:

```text
$ cp /usr/bin/sleep trabajo/programa/balanza
$ trabajo/programa/balanza 100000 &   (pid=612)
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/612/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  /proc/612/exe
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  trabajo/programa/balanza
$ mv trabajo/programa/balanza.nueva trabajo/programa/balanza
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/612/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza (deleted)
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  /proc/612/exe
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  trabajo/programa/balanza
REVISAR  proceso: hay archivos viejos en uso en 612 (el programa)

$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/645/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  /proc/645/exe
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  trabajo/programa/balanza
bien     proceso: 645 usa los archivos que están ahora en la carpeta

$ ldd /usr/bin/sleep | awk '/libc\.so/ {print $3}'
/lib/x86_64-linux-gnu/libc.so.6
$ grep -m1 "libc\.so" /proc/$pid/maps
7f2fb1433000-7f2fb145b000 r--p 00000000 00:32 4734408                    /home/vos/09-que-version-corre/trabajo/programa/libc.so.6
bien     proceso: 683 usa los archivos que están ahora en la carpeta
$ mv trabajo/programa/libc.nueva trabajo/programa/libc.so.6
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/683/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ grep -m1 "libc\.so" /proc/$pid/maps
7f2fb1433000-7f2fb145b000 r--p 00000000 00:32 4734408                    /home/vos/09-que-version-corre/trabajo/programa/libc.so.6 (deleted)
REVISAR  proceso: hay archivos viejos en uso en 683 (una biblioteca)
bien     proceso: 709 usa los archivos que están ahora en la carpeta
```

**Salidas E.** `apt` reinstala `coreutils`, que trae `sleep`, y `libc6`, con un `sleep` andando. Primero antes y después al terminar:

```text
$ cat /evidencia/antes.txt
lrwxrwxrwx 1 root root 0 Dec 23 19:16 /proc/8/exe -> /usr/bin/sleep
7fb4b3515000-7fb4b353d000 r--p 00000000 00:34 4729690                    /usr/lib/x86_64-linux-gnu/libc.so.6
$ cat /evidencia/despues.txt
lrwxrwxrwx 1 root root 0 Dec 23 19:16 /proc/8/exe -> /usr/bin/sleep (deleted)
7fb4b3515000-7fb4b353d000 r--p 00000000 00:34 4729690                    /usr/lib/x86_64-linux-gnu/libc.so.6 (deleted)
```

**Salidas F.** Los ocho casos de la ronda 8:

```text
CASO 1. Equipo con Debian trixie, paquete zumbido
  versión del paquete          13.4-1
  versión del paquete fuente   13.4-1
  aviso del proyecto original  corregido en el paquete 1:4.0-2
  el rastreador dice           Release      Fixed Version
                               (unstable)   1:4.0-2

CASO 2. Equipo con Debian trixie, paquete melario
  versión del paquete          4.2-1+deb13u9
  versión del paquete fuente   4.2-1+deb13u9
  aviso del proyecto original  anterior a 4.3
  el rastreador dice           Release      Fixed Version
                               trixie       4.2-1+deb13u10
                               (unstable)   4.3-1

CASO 3. Equipo con Debian forky, paquete propoleo
  versión del paquete          2.6.0-4
  versión del paquete fuente   2.6.0-4
  aviso del proyecto original  hasta 2.6.0 inclusive
  el rastreador dice           Release      Fixed Version
                               trixie       2.4.4-2+deb13u1
                               (unstable)   (unfixed)

CASO 4. Equipo con Debian trixie, paquete colmenar
  versión del paquete          2.8.4-2+deb13u2
  versión del paquete fuente   2.8.4-2+deb13u2
  aviso del proyecto original  anterior a 2.9.0
  el rastreador dice           Release      Fixed Version
                               bookworm     2.4.1-1+deb12u3
                               trixie       2.8.4-2+deb13u2
                               (unstable)   2.9.0-1

CASO 5. Equipo con Debian trixie, paquete ahumador
  versión del paquete          2.5.4-1~deb13u1
  versión del paquete fuente   2.5.4-1~deb13u1
  aviso del proyecto original  anterior a 2.5.4
  el rastreador dice           Release      Fixed Version
                               trixie       2.5.4-1~deb13u1
                               (unstable)   2.5.4-1

CASO 6. Equipo con Debian trixie, paquete panalsync
  versión del paquete          2.4.1-3+deb13u3
  versión del paquete fuente   2.4.1-3+deb13u3
  aviso del proyecto original  anterior a 2.5.0
  el rastreador dice           Release      Fixed Version
                               trixie       2.4.1-3+deb13u3
                               (unstable)   2.5.0-1

CASO 7. Equipo con Debian bookworm, paquete piquera
  versión del paquete          2.4.2-5
  versión del paquete fuente   2.4.2-5
  aviso del proyecto original  anterior a 2.7.1
  el rastreador dice           Release      Fixed Version
                               bookworm     (not affected)
                               (unstable)   2.7.1-1

CASO 8. Equipo con Debian trixie, paquete trashumar
  versión del paquete          1:4.2.0-7+really2.14.5-1
  versión del paquete fuente   2.14.5-1
  aviso del proyecto original  anterior a 2.14.6
  el rastreador dice           Release      Fixed Version
                               (unstable)   2.14.5-2
```

> **Fuente:** las lecturas de la parte 1 son [El manual del Administrador de Debian, §6.6](https://debian-handbook.info/browse/es-ES/stable/sect.package-authentication.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es), y las [preguntas frecuentes de seguridad de Debian](https://www.debian.org/security/faq.es.html), que solo se enlazan. Las versiones de las copias fechadas son datos del [rastreador de seguridad de Debian](https://security-tracker.debian.org/tracker/), leídos el 23 de diciembre de 2026; las descripciones son propias, salvo lo que va entre comillas, traducido. Las opciones de los programas, de [sqv(1)](https://manpages.debian.org/trixie/sqv/sqv.1.en.html) y [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html). El laboratorio y los casos son propios.
