# Casos para validarte Arquitectura de computadoras y sistemas operativos

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 16. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

**Se resuelven en papel.** Las salidas están **preparadas**: las escribimos para el caso, a partir de la documentación, y no salen de una máquina que hayamos corrido. No hace falta abrir una terminal. Las órdenes con `sudo` son de una máquina virtual del caso: leelas, no las corras en tu computadora.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**: por escrito, en voz alta grabándote o explicándoselo a otra persona. Guardá lo que respondiste, también las cuentas. Calculá entre 35 y 45 minutos para responder y unos 15 para cotejar; es una estimación, no un límite.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato nuevo de la pregunta 5. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. El síntoma se parece y la causa no: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae cinco preguntas, una por criterio de la lista. Lo que hace falta y no se vio en las clases está explicado en el caso.

---

## Caso A · La estación del aeroclub

Un aeroclub tiene una máquina virtual con Debian. Un programa propio, `barometro`, corre con la cuenta `aire`. Lee la presión al arrancar y después cada 5 minutos. En cada lectura abre `/run/sensor/ultima.txt`, que otro programa reescribe con el último valor, lo lee y agrega una línea a su log, `/var/log/barometro.log`. Ese log lo abre una sola vez, al arrancar, y empieza de cero.

Hoy es viernes 6 de noviembre, son las 9:05, y no hay presiones desde anoche. Ya había pasado:

| Arranque de `barometro` | Primera lectura con error |
|---|---|
| Jueves 29/10, 10:00 | Domingo 1/11, 23:00 |
| Lunes 2/11, 8:00 | Jueves 5/11, 21:00 |

El lunes alguien reinició el programa y volvió a andar. Nadie buscó la causa. Hoy, antes de tocar nada, Noa junta esto:

```
$ sudo tail -n 1 /var/log/barometro.log
vie 09:00 ERROR: no pude abrir la medicion
$ sudo grep -m 1 -B 1 ERROR /var/log/barometro.log
jue 20:55 presion 1012.1
jue 21:00 ERROR: no pude abrir la medicion
$ ls -l /run/sensor/ultima.txt
-rw-r--r-- 1 root root 7 Nov  6 09:00 /run/sensor/ultima.txt
$ sudo -u aire cat /run/sensor/ultima.txt
1013.2
$ df -h /var/log
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G  6.2G   13G  33% /
$ ps -C barometro -o pid,user,nlwp,stat,rss,args
    PID USER     NLWP STAT   RSS COMMAND
    911 aire        1 S     3120 /opt/barometro/barometro
```

Después mira el proceso por dentro. `/proc/911/fd` tiene una entrada por cada descriptor abierto del proceso 911. En `limits`, el tope que rige es el primer número. `strace -p` se engancha a un proceso que ya está corriendo.

```
$ sudo ls /proc/911/fd | wc -l
1024
$ sudo ls -l /proc/911/fd | tail -n 3
lr-x------ 1 aire aire 64 Nov  6 09:02 997 -> /run/sensor/ultima.txt
lr-x------ 1 aire aire 64 Nov  6 09:02 998 -> /run/sensor/ultima.txt
lr-x------ 1 aire aire 64 Nov  6 09:02 999 -> /run/sensor/ultima.txt
$ sudo grep 'open files' /proc/911/limits
Max open files            1024                 524288               files
$ sudo strace -p 911 -e trace=openat,read,write,close
strace: Process 911 attached
openat(AT_FDCWD, "/run/sensor/ultima.txt", O_RDONLY) = -1 EMFILE (Too many open files)
write(3, "vie 09:05 ERROR: no pude abrir l"..., 43) = 43
```

En la mesa del aeroclub proponen:

- Beto: «Es un permiso: `chmod 666` a la medición y listo.»
- Carmen: «Reinicialo todas las noches, que con eso anda.»
- Dami: «Subile el tope de archivos abiertos a 4096.»
- Eli: «Le falta memoria a la máquina.»

El código de `barometro` lo escribió un socio, que lo puede cambiar.

1. **Leer la evidencia.** ¿Qué error recibe el programa, quién se lo da y en qué pedido? Elegí tres salidas y decí qué descarta o qué muestra cada una. Separá lo que se ve de lo que deducís.
2. **Separar las causas.** El log dice «no pude abrir». Compará por lo menos dos causas que darían ese mensaje. ¿Qué prueba de las de arriba da distinto según cuál sea, y qué daría con cada una? Decí cuál queda en pie y comprobala con una cuenta: ¿por qué falla a las 85 horas de arrancar?
3. **Reparar.** ¿Qué hay que cambiar para que no vuelva? ¿Qué harías hoy para recuperar el servicio? Decí qué consigue y qué no cada propuesta de la mesa. Decí también qué guardarías antes de tocar algo.
4. **Explicar el mecanismo.** A las 9:02, `cat` abre la medición con la cuenta `aire`, y `barometro`, con la misma cuenta, no puede. ¿Por qué? ¿Y por qué reiniciarlo lo «cura»?
5. **Predecir y comprobar.** Eligen lo de Dami: suben el tope a 4096 y reinician `barometro` el viernes a las 10:00, sin cambiar el código. Antes de leer «Para comparar», escribí cuántas entradas va a haber en `/proc/PID/fd` el sábado a las 10:02, cuándo va a volver a fallar y de dónde sacás cada número.

### Para comparar (A)

**Dato nuevo, también preparado.** El sábado a las 10:02:

```
$ sudo ls /proc/1207/fd | wc -l
293
```

El domingo a las 12:00 el socio instala una versión que cierra la medición después de leerla. El lunes a las 12:02, el mismo comando, con el PID nuevo, da `4`. ¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra este dato. **Escribilo antes de seguir leyendo.**

- **Leer la evidencia.** El kernel contesta `EMFILE` al `openat` de la medición: el proceso llegó a su tope de descriptores. El mensaje del log lo escribe `barometro`, que tapa ese detalle. Qué aporta cada salida: `ls -l` y el `cat` con la cuenta `aire` muestran que el archivo está y que esa cuenta puede leerlo; `df` y el `write` que devuelve 43, que el log se puede escribir; `ps`, que es un solo proceso, de un hilo y con poca memoria; `/proc/911/fd`, que hay 1024 descriptores, y los que se ven llevan al mismo archivo. Se ve que está lleno. Que no los cierra se deduce: la traza de una lectura fallida no llega a un `close`. Clases 7, 9 y 16.
- **Separar las causas.** Darían el mismo mensaje un permiso que falta, un archivo que no está, y un proceso o una máquina sin descriptores. El `cat` con la misma cuenta separa: con un permiso o un archivo faltante, también fallaría. El nombre del error lo confirma: serían `EACCES` o `ENOENT`, y si el tope alcanzado fuera el de toda la máquina, `ENFILE`. La cuenta: 1024 − 4 (0, 1, 2 y el log) = 1020 lecturas que entran. La primera es al arrancar, así que la 1021 llega 1020 × 5 = 5100 minutos después: **85 horas**, las de los dos períodos de la tabla. Un permiso no se vence cada 85 horas. También vale decir que en `cat` y en `barometro` la única diferencia es el proceso, si después usás los 1024. Clases 7, 9 y 16.
- **Reparar.** Cambiar el código para que cierre el archivo después de cada lectura, también cuando la lectura falla. Vale igual abrirlo una vez y volver al principio en cada vuelta, porque el otro programa reescribe el mismo archivo. Hoy: guardar estas salidas **y una copia de `/var/log/barometro.log`**, y recién después reiniciar, que recupera el servicio. Sin la copia se pierden las presiones desde el lunes, porque el programa empieza el log de cero. Lo de Beto no ataca nada, y deja que cualquier cuenta cambie la medición. Lo de Carmen **funciona** mientras no pasen 85 horas entre reinicios, y puede ser un arreglo provisorio razonable si antes de cada reinicio se copia el log, que se vacía cada vez; el defecto sigue, y si se saltean unas noches, vuelve. Lo de Dami posterga la falla, y también pide reiniciar: antes, la copia del log. Lo de Eli no tiene apoyo: el proceso usa unos 3 MB y el error no es de memoria. Clases 7, 14 y 16.
- **Explicar el mecanismo.** El tope es **de cada proceso**, no de la cuenta. `cat` es otro proceso, con su propia tabla de descriptores casi vacía. `barometro` acumuló uno por lectura y no le queda lugar. Cuando un proceso termina, el kernel cierra todos sus descriptores: el nuevo arranca con cuatro. Por eso reiniciar borra el síntoma y también la evidencia, incluido el log. Clases 4, 7 y 16.
- **Predecir y comprobar.** Entre el viernes a las 10:00 y el sábado a las 10:00 hay 289 lecturas, contando la primera: 288 intervalos más una. Con los 4 del arranque, **293**. Ahora entran 4096 − 4 = 4092 lecturas; la siguiente cae 4092 × 5 = 20 460 minutos después, 14 días y 5 horas: **viernes 20/11 a las 15:00**. Si diste 292 porque contaste intervalos y no lecturas, el razonamiento está bien y la cuenta se corrige. La cifra era arriesgada: otro ritmo la habría refutado. El `4` del lunes sostiene que la versión nueva cierra el archivo. No demuestra que lo cierre también cuando la lectura falla, y las presiones que faltan no vuelven. Un `5` también habría sido compatible, si se miraba justo durante una lectura. Clases 7, 15 y 16.

---

## Caso A2 · Variante (otro día)

Un grupo de apicultura pesa una colmena para saber cuándo entra néctar. La balanza está conectada por USB a una máquina virtual con Debian. Un script corre todo el día con la cuenta `colmenas`, que no puede usar `sudo`:

```bash
#!/bin/bash
# rueda.sh: pesa la colmena cada 10 minutos
while true; do
  ./pesar >> pesos.txt &
  sleep 600
done
```

El `&` lanza `pesar` y sigue con la línea de abajo sin esperarlo. `pesar` es un programa ya compilado, de dos hilos. Un hilo es una tarea que corre adentro de un proceso; todo proceso tiene por lo menos uno. `pesar` abre la balanza en `/dev/ttyUSB0`, espera a que mande un peso, lo escribe con la hora y termina. Siempre tardó un segundo.

Hoy es jueves 12 de noviembre, son las 14:05, y el último peso es de las 6:10. La máquina no se reinició. Cuando la cuenta tiene 200 hilos en total, el kernel no le deja crear más. Una administradora, que sí tiene `sudo`, junta esto:

```
$ tail -n 1 pesos.txt
jue 06:10 41.8
$ df -h . | tail -n 1
/dev/sda1        20G  7.1G   12G  38% /
$ pgrep -u colmenas -c pesar
47
$ ps -u colmenas -o pid,ppid,nlwp,stat,lstart,args | grep -E 'rueda|pesar' | head -n 4
    640     598    1 S    Wed Nov 11 18:00:02 2026 /bin/bash ./rueda.sh
   2210     640    2 Sl   Thu Nov 12 06:20:02 2026 ./pesar
   2231     640    2 Sl   Thu Nov 12 06:30:02 2026 ./pesar
   2252     640    2 Sl   Thu Nov 12 06:40:02 2026 ./pesar
$ ps -u colmenas -L --no-headers | wc -l
100
$ free -m
               total        used        free      shared  buff/cache   available
Mem:            1967         431         702           4         980        1535
$ sudo strace -p 2210
strace: Process 2210 attached
read(3, 
$ sudo ls -l /proc/2210/fd/3
lrwx------ 1 colmenas colmenas 64 Nov 12 14:04 /proc/2210/fd/3 -> /dev/ttyUSB0
```

`NLWP` es cuántos hilos tiene el proceso, y `ps -L` escribe una línea por cada hilo, no por cada proceso. La línea de `read` quedó así, sin cerrar, durante los dos minutos que la administradora miró. En el grupo proponen:

- Fabi: «Matá `rueda.sh` y lanzalo de nuevo, que se limpia todo.»
- Gael: «Ya llegó al tope de la cuenta. Que lo suban a 1000.»
- Hebe: «Tantos programas se comieron la memoria.»
- Iris: «Parar `rueda.sh`, cerrar los `pesar` que quedaron y volver a lanzarlo.»

1. **Leer la evidencia.** ¿Qué está haciendo el proceso 2210? ¿Qué te dicen el 47, el 100 y la columna `NLWP`? Separá lo que se ve de lo que deducís.
2. **Separar las causas.** No hay pesos nuevos. Compará por lo menos dos causas: `rueda.sh` dejó de lanzar, `pesar` no llega a escribir, `pesar` espera algo que no viene, la cuenta llegó al tope. ¿Cuál queda en pie? ¿Qué salida la separa de las otras, y qué mostraría si la causa fuera otra?
3. **Reparar.** ¿En qué orden trabajarías hoy? ¿Qué cambiarías en `rueda.sh` para que, si la balanza vuelve a callarse, no se junten procesos? Decí qué consigue y qué no cada propuesta. Decí también qué guardarías antes de tocar algo.
4. **Explicar el mecanismo.** ¿Por qué hay 47 `pesar` y no uno? ¿Por qué hasta ayer el mismo script no los juntaba?
5. **Predecir y comprobar.** A las 14:06 hacen lo de Fabi: matan solo el proceso 640 y vuelven a lanzar `rueda.sh`. No tocan la balanza. Antes de leer «Para comparar», escribí qué va a mostrar `ps` a las 14:07: cuántos `pesar`, quién es el padre de cada uno, si va a haber un peso nuevo y por qué.

### Para comparar (A2)

**Dato nuevo, también preparado.** A las 14:07. La primera orden cuenta los `pesar` según su PPID:

```
$ ps -u colmenas -o ppid= -o comm= | grep pesar | sort | uniq -c
     47       1 pesar
      1    4873 pesar
$ tail -n 1 pesos.txt
jue 06:10 41.8
```

A las 14:10 paran `rueda.sh`, cierran los 48 y prueban a mano. `timeout 60` corta un programa si no terminó en 60 segundos, y en ese caso sale con 124:

```
$ timeout 60 ./pesar; echo "salida: $?"
salida: 124
```

Alguien desenchufa y vuelve a enchufar la balanza, y se repite:

```
$ timeout 60 ./pesar; echo "salida: $?"
jue 14:26 42.3
salida: 0
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Leer la evidencia.** 2210 está bloqueado en un `read` sobre el descriptor 3, que es la balanza: pidió datos y no llegó nada. Hay 47 procesos distintos, cada uno con dos hilos: 94 hilos. Los otros 6 de la cuenta son del resto (`rueda.sh`, su `sleep`, la sesión). `strace` se miró en uno solo; que los otros 46 esperan lo mismo se deduce de que están dormidos y lanzados por el mismo script. Clases 4, 5 y 7.
- **Separar las causas.** `rueda.sh` sigue lanzando: de 6:20 a 14:00, cada 10 minutos, son 47 vueltas, y hay 47. El disco tiene lugar, y la traza muestra que `pesar` está en `read`; si no pudiera escribir, se vería un `write` con error. El tope es de 200 hilos y hay 100: no se llegó. Queda la espera de la balanza, y la separa la traza junto con `/proc/2210/fd/3`. También vale separar primero por la cantidad de procesos: si `rueda.sh` no lanzara, no crecería. Lo que las salidas **no** dicen es por qué calla la balanza: el cable, la corriente o la balanza misma. Clases 4, 5, 7 y 16.
- **Reparar.** Un orden razonable: guardar las salidas y una copia de `pesos.txt`, parar `rueda.sh`, mirar la lista de `pesar` y cerrarlos (la cuenta puede: son suyos), revisar la balanza, probar `pesar` una vez a mano y recién ahí volver a lanzar. En el script, que una vuelta no pueda quedar esperando sin fin: sacar el `&` y usar `timeout 60 ./pesar >> pesos.txt`, y avisar si no sale con 0. También vale no lanzar otro si el anterior sigue; evita que se junten, aunque ese uno siga trabado. Sacar solo el `&` deja un único proceso esperando y ningún aviso. Lo de Fabi no limpia nada (pregunta 5). Lo de Gael no hace falta hoy y no trae pesos: solo daría más tiempo antes del tope. A Hebe la contradicen los 1535 MB disponibles. Lo de Iris limpia de verdad, y es parte del arreglo; sola, con la balanza callada, vuelve a juntar de a uno. Clases 4, 11, 14 y 16.
- **Explicar el mecanismo.** Por el `&`, `rueda.sh` no espera a que `pesar` termine: lanza otro a los 10 minutos, haya terminado o no. Hasta ayer cada uno duraba un segundo y nunca coincidían dos. Cuando la balanza se calló, cada `pesar` quedó bloqueado y siguió existiendo. Un proceso bloqueado casi no usa CPU, y por eso la máquina no se siente lenta; sí ocupa lugar en la cuenta. De seguir así, entran 97 `pesar` (6 + 97 × 2 = 200), y la vuelta de las 22:30 ya no tendría lugar. Esta última cuenta no se pedía. Clases 4, 5 y 6.
- **Predecir y comprobar.** **48 `pesar`**: los 47 de antes y el que lanza el nuevo `rueda.sh` apenas arranca. Matar al padre no mata a los hijos. Los 47 pasan a otro padre, acá el PID 1; si dijiste «los adopta el proceso 1 u otro que cumpla esa función», también vale. Y no hay peso nuevo, porque la balanza sigue callada. El 124 muestra que `pesar` no terminó en 60 segundos, y el 0 de después, que esa vez llegó un peso. No demuestran qué falló en la balanza ni que no vuelva a pasar: desenchufar pudo arreglar un contacto, reiniciar la balanza o las dos cosas. Los pesos de la mañana no se recuperan. Clases 6, 11 y 16.

---

## Caso B · El cartel del acuario

Un acuario muestra el horario del día en una pantalla del hall. La página la sirve un contenedor, en una máquina virtual con Debian y Docker Engine:

```
docker run -d --name cartel --user 1200:1200 \
  -p 127.0.0.1:8085:8000 \
  -v /srv/acuario/horarios.txt:/datos/horarios.txt:ro \
  cartel:2.1
```

Quien escribió el programa dice que lee `/datos/horarios.txt` en cada pedido. Hasta ayer el archivo se corregía a mano, abriéndolo y guardándolo en el mismo lugar, y la pantalla cambiaba enseguida. Desde hoy se usa un script que prepara la versión nueva al lado y la pone de un solo paso, para que nadie lea un archivo por la mitad:

```bash
#!/bin/bash
# cambiar.sh ARCHIVO: publica el horario del día
cd /srv/acuario || exit 1
cp "$1" nuevo.tmp || exit 1
chmod 644 nuevo.tmp || exit 1
mv nuevo.tmp horarios.txt || exit 1
echo "publicado"
```

Es sábado y la pantalla muestra lo del viernes. Joaco junta esto. `docker exec` corre un programa adentro del contenedor. En `stat`, `%i` es el inode, `%h` la cantidad de enlaces y `%a` los permisos:

```
$ ./cambiar.sh sabado.txt; echo "salida: $?"
publicado
salida: 0
$ cat /srv/acuario/horarios.txt
sabado pinguinos 16 h
$ curl -s http://127.0.0.1:8085/
viernes pinguinos 11 h
$ docker exec cartel cat /datos/horarios.txt
viernes pinguinos 11 h
$ stat -c '%i %h %a %n' /srv/acuario/horarios.txt
262410 1 644 /srv/acuario/horarios.txt
$ docker exec cartel stat -c '%i %h %a %n' /datos/horarios.txt
262377 0 644 /datos/horarios.txt
```

En el equipo proponen:

- Kari: «El contenedor corre con la cuenta 1200 y no puede leer. `chmod 777`.»
- Lalo: «Sacale el `:ro`, que por eso no se actualiza.»
- Mica: «`docker restart cartel` después de cada cambio.»
- Nico: «En el script, en vez de `mv`, escribir adentro del que está: `cat nuevo.tmp > horarios.txt`.»
- Oli: «Montar una carpeta, no el archivo suelto.»

1. **Leer la evidencia.** ¿Qué archivo lee cada uno: el `cat` de afuera, el de adentro y la página? ¿Con qué dos datos lo sabés? Separá lo que se ve de lo que deducís.
2. **Separar las causas.** La página muestra algo viejo. Puede ser que el programa haya guardado los datos en memoria al arrancar, que el script no haya publicado, o que adentro y afuera no se mire el mismo archivo. ¿Cuál queda en pie? ¿Qué salida separa esas causas, y qué mostraría con cada una?
3. **Reparar.** ¿Qué cambiarías para que el horario de mañana aparezca solo? Decí qué consigue y qué no cada propuesta, y si alguna sirve para salir del paso hoy. Decí también qué guardarías antes de tocar algo.
4. **Explicar el mecanismo.** ¿Qué hizo `mv` con el nombre y con los inodes? ¿Por qué corregir el archivo a mano, en el mismo lugar, sí se veía adentro?
5. **Predecir y comprobar.** Pasan lo que se publica a `/srv/acuario/publico`, cambian el script para que trabaje ahí y recrean el contenedor con `-v /srv/acuario/publico:/datos:ro`. Después corren `./cambiar.sh domingo.txt` **sin reiniciar nada**. Antes de leer «Para comparar», escribí qué va a mostrar la página y cómo van a ser, uno respecto del otro, los inodes de adentro y de afuera. Decí por qué.

### Para comparar (B)

**Dato nuevo, también preparado.** Después de `./cambiar.sh domingo.txt`:

```
$ curl -s http://127.0.0.1:8085/
domingo pulpos 15 h
$ stat -c '%i %h %n' /srv/acuario/publico/horarios.txt
262455 1 /srv/acuario/publico/horarios.txt
$ docker exec cartel stat -c '%i %h %n' /datos/horarios.txt
262455 1 /datos/horarios.txt
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra este dato. **Escribilo antes de seguir leyendo.**

- **Leer la evidencia.** Afuera, el nombre lleva al inode 262410, con lo del sábado. Adentro, `/datos/horarios.txt` lleva al 262377, con lo del viernes. Son dos archivos distintos, y lo dicen el número y el contenido. El 262377 tiene **0 enlaces**: ya no hay ningún nombre que lleve a él en la carpeta, y sigue existiendo porque el montaje lo usa. Que la página lee el de adentro se deduce de que da el mismo texto y de lo que dice quien escribió el programa. Clases 8 y 10.
- **Separar las causas.** El `cat` de afuera descarta que el script no haya publicado: daría el viernes. El `docker exec … cat` separa las otras dos: es un programa nuevo, que no guardó nada en memoria, y también lee el viernes. Si el problema fuera la memoria del programa, ese `cat` habría dado el sábado. Entonces lo viejo está en el archivo que se ve adentro. Los inodes lo terminan de mostrar. No queda demostrado que el programa no guarde nada **además**; eso se sabe recién cuando el archivo de adentro cambia. Clases 8, 10, 13 y 16.
- **Reparar.** Antes de tocar: guardar estas salidas, una copia de `cambiar.sh` y el `docker run` con el que se lanzó, porque para recrear el contenedor hay que quitarlo. Lo de Oli: con la carpeta montada, adentro se busca el nombre en esa carpeta cada vez, y se encuentra el archivo nuevo. Conviene una carpeta con solo lo que se publica, y hay que recrear el contenedor, porque un montaje no se cambia andando. Lo de Mica **sirve para hoy**, porque al arrancar se vuelve a montar el archivo que tiene el nombre en ese momento; también vale como arreglo estable si el reinicio va dentro del script y se acepta el corte. Lo de Nico, solo, hoy no alcanza: afuera el nombre ya lleva a otro inode. Con un reinicio primero, sirve de ahí en más, y se pierde lo que buscaba el `mv`: alguien puede leer el archivo a medio escribir. Lo de Kari no ataca la causa: es `644` y adentro se lee. Lo de Lalo tampoco: `:ro` impide que el contenedor escriba, no que vea los cambios de afuera. Clases 8, 9, 10 y 14.
- **Explicar el mecanismo.** `mv` no tocó los bytes del viernes: hizo que el nombre `horarios.txt` llevara al inode nuevo. El montaje de un archivo suelto quedó atado al inode que había al arrancar, no al nombre. Corregir a mano en el mismo lugar cambiaba los bytes de **ese** inode, y se veía por los dos lados. Algunos editores guardan con un archivo nuevo y un cambio de nombre: con uno así, la falla habría aparecido antes. Clases 8 y 10.
- **Predecir y comprobar.** La página muestra el domingo, y adentro y afuera dan **el mismo inode**, con 1 enlace. El número en sí no se puede predecir; la igualdad, sí, y podía salir mal. Como la página cambió sin reiniciar, ahora sí se sabe que el programa no se queda con los datos del arranque. No demuestra que el cartel vuelva si se reinicia la máquina: así como se lo lanzó, sin `--restart`, Docker no lo arranca solo. Tampoco que el horario esté bien escrito. Clases 8, 10, 13 y 16.

---

## Caso B2 · Variante (otro día)

Una hemeroteca publica la lista de los diarios que digitaliza. Hay una carpeta por mes, y `actual` es un enlace simbólico a la del mes en curso. La página la sirve un contenedor, en una máquina virtual con Debian y Docker Engine, que está andando desde el lunes 5 de octubre:

```
docker run -d --name visor \
  -p 127.0.0.1:8086:8000 \
  -v /srv/hemeroteca/actual:/datos:ro \
  visor:1.4
```

El programa lee `/datos/lista.txt` en cada pedido. Durante octubre, cada cambio de la lista se vio enseguida, también cuando se la reemplazaba con `mv`. El lunes 2 de noviembre corrió el script del mes, que hace esto y termina bien:

```
ln -sfn /srv/hemeroteca/2026-11 /srv/hemeroteca/actual
```

Es martes 3 y la página sigue mostrando octubre. Pao junta esto. En `stat`, `%i` es el inode y `%h` la cantidad de enlaces:

```
$ ls -l /srv/hemeroteca
total 8
drwxr-xr-x 2 root root 4096 Oct 30 17:40 2026-10
drwxr-xr-x 2 root root 4096 Nov  2 09:15 2026-11
lrwxrwxrwx 1 root root   23 Nov  2 08:00 actual -> /srv/hemeroteca/2026-11
$ cat /srv/hemeroteca/actual/lista.txt
noviembre 212 diarios
$ curl -s http://127.0.0.1:8086/
octubre 340 diarios
$ docker exec visor cat /datos/lista.txt
octubre 340 diarios
$ stat -c '%i %h %n' /srv/hemeroteca/2026-10/lista.txt /srv/hemeroteca/2026-11/lista.txt
393301 1 /srv/hemeroteca/2026-10/lista.txt
393388 1 /srv/hemeroteca/2026-11/lista.txt
$ docker exec visor stat -c '%i %h %n' /datos/lista.txt
393301 1 /datos/lista.txt
```

En la hemeroteca proponen:

- Quimey: «Hay que montar la carpeta, no un archivo.»
- Rena: «Reiniciar el contenedor el primer día hábil de cada mes.»
- Santi: «Borrá `2026-10`, así no le queda otra que leer noviembre.»
- Tati: «Montar `/srv/hemeroteca` entera y que el programa lea `/datos/actual/lista.txt`.»

1. **Leer la evidencia.** ¿Qué carpeta se ve adentro del contenedor? ¿Qué dato lo prueba? ¿Qué te dice que ese archivo tenga 1 enlace y no 0? Separá lo que se ve de lo que deducís.
2. **Separar las causas.** Compará por lo menos dos causas: el enlace quedó mal, el programa guarda los datos en memoria, reemplazaron la lista con `mv`, el contenedor quedó con la carpeta vieja. ¿Cuál queda en pie? ¿Qué dato descarta las otras, y qué se vería si fueran ciertas?
3. **Reparar.** ¿Qué harías hoy y qué cambiarías para diciembre? Decí qué consigue y qué no cada propuesta. Decí también qué guardarías antes de tocar algo.
4. **Explicar el mecanismo.** ¿Cuándo se siguió el enlace `actual` para armar el montaje? ¿Por qué en octubre se veían los cambios de la lista, y el cambio del enlace no se ve?
5. **Predecir y comprobar.** Hacen lo de Tati: recrean el contenedor con `-v /srv/hemeroteca:/datos:ro` y le indican al programa que lea `/datos/actual/lista.txt`. No tocan el enlace. Antes de leer «Para comparar», escribí qué va a dar `docker exec visor cat /datos/actual/lista.txt` y qué va a dar `cat /srv/hemeroteca/actual/lista.txt` afuera. Decí por qué.

### Para comparar (B2)

**Dato nuevo, también preparado.** Con el contenedor recreado y el enlace sin tocar:

```
$ docker exec visor cat /datos/actual/lista.txt
cat: /datos/actual/lista.txt: No such file or directory
$ cat /srv/hemeroteca/actual/lista.txt
noviembre 212 diarios
```

Después cambian solo el enlace, sin reiniciar el contenedor:

```
$ cd /srv/hemeroteca && ln -sfn 2026-11 actual
$ docker exec visor cat /datos/actual/lista.txt
noviembre 212 diarios
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestra este dato. **Escribilo antes de seguir leyendo.**

- **Leer la evidencia.** Adentro se ve `2026-10`: el inode de `/datos/lista.txt`, 393301, es el de `2026-10/lista.txt`, y el contenido coincide. Que tenga 1 enlace dice que su nombre sigue estando en la carpeta de octubre: nadie lo reemplazó ni lo borró. Que el montaje quedó en esa carpeta desde el arranque se deduce de eso y de la fecha en que se lanzó. Clases 8 y 10.
- **Separar las causas.** El enlace está bien: `ls -l` y el `cat` de afuera llevan a noviembre. No es la memoria del programa: `docker exec … cat` es otro programa y también lee octubre, cuando con ese problema habría dado noviembre; además, en octubre los cambios se veían. No es un `mv` de la lista: el archivo de adentro conserva su nombre, y con una carpeta montada ese cambio se habría visto. Queda el montaje sobre la carpeta anterior, y lo separan los inodes. Clases 8, 10 y 16.
- **Reparar.** Antes de tocar: guardar estas salidas, sobre todo los inodes que se ven adentro, que cambian al reiniciar, y el `docker run` con el que se lanzó. Hoy: `docker restart visor` rehace el montaje y sigue el enlace de nuevo. Esto último sale de leer el código de Docker, en la versión 28.5.1; no lo corrimos. Para diciembre hay por lo menos dos arreglos válidos. Uno: que el script del mes reinicie el contenedor después de cambiar el enlace y compruebe la página; es lo de Rena sin depender de que alguien se acuerde. Otro: lo de Tati **con un enlace relativo**, que no necesita reinicio y a cambio deja a la vista del contenedor todos los meses. Lo de Quimey ya está hecho: lo montado es una carpeta. Lo de Santi destruye los diarios de octubre, y el contenedor no pasaría a noviembre: quedaría mirando una carpeta vacía. Clases 8, 10, 14 y 16.
- **Explicar el mecanismo.** El enlace se siguió **una vez**, al arrancar el contenedor. El montaje quedó en la carpeta a la que llegó, `2026-10`, y no en el nombre `actual`. En octubre los cambios pasaban dentro de esa carpeta: el nombre `lista.txt` se busca ahí en cada pedido, y por eso se veía hasta un `mv`. Cambiar el enlace, en cambio, es un cambio en la carpeta de arriba, que el contenedor no vuelve a mirar. Clases 8 y 10.
- **Predecir y comprobar.** Adentro da `No such file or directory`, y afuera, noviembre. El enlace guarda el texto `/srv/hemeroteca/2026-11`, una ruta que empieza en la raíz, y la raíz de adentro es otra: ahí no hay `/srv/hemeroteca`. Con `2026-11`, relativo, se busca al lado del propio enlace, y sirve en los dos lados. Si predijiste que iba a andar porque «ahora está todo montado», fijate qué ruta guarda el enlace. El segundo dato muestra que se ve noviembre. No muestra todavía que el cambio de diciembre ande solo: conviene probarlo antes, con un mes de prueba y mirando la página, no solo el `cat`. Clases 8, 10 y 16.
