# Un repaso, un diagnóstico y un ensayo

**Ayuda permitida: documentación** en los tramos 1 y 5. En los tramos 2, 3 y 4, **sin ayuda**: ni asistente, ni buscador, ni apuntes. Es la condición de la evaluación. Todo es gratis y sin cuenta.

**Antes de comprobar**, escribí qué esperás ver. **Después**, compará y explicá la diferencia.

**Dónde trabajar.** Anotá cuál elegiste:

- **En una carpeta:** cualquier terminal con Bash, en Linux, en macOS o en Windows con [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Los scripts nuevos de esta clase se probaron solo en macOS: falta probarlos en Linux y en WSL, con Bash 5 y las herramientas de GNU. Se hacen los cinco tramos completos, sin `sudo` y sin máquina virtual.
- **En papel:** los tramos 2 y 3 son en papel para todas las vías. En el 1, comparás con la solución. El 4 trae su propia instancia para papel. En el 5, armás la lista de archivos y el informe a mano. Anotá «predicho», no «ejecutado».
- **En tu máquina virtual:** el tramo 4 tiene una parte aparte, para romper y reparar el servidor de verdad. No reemplaza a las otras.

**Los tramos 3 y 4, sin conexión.** Antes de desconectarte, dejá listo lo del tramo 4: `2-sitio.sh` y `3-servicio.sh`, que están en la solución de la clase 14; el imitador en `/tmp/imita`, que está en la práctica de la 15 y pudo borrarse al reiniciar; y `armar.sh` y `romper.sh`, copiados sin leer los casos. Ese rato es parte de los 25 minutos de preparación del tramo 4. Después copiá o imprimí las consignas de los dos y desconectate. Volvé a conectarte para ver la solución.

**Dónde cortar.** Son cuatro sesiones. Si podés, dejá al menos un día entre una y otra:

1. La pregunta previa, el repaso, las lecturas con sus chequeos y el tramo 1 (86 min).
2. Los tramos 2 y 3 (95 min).
3. Los tramos 4 y 5 (90 min).
4. El error plantado, los casos nuevos y la entrega (60 min).

## 1. El archivo que no se mueve (25 min)

1. Abrí el capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), en inglés, en §39.16, «Permission Bits And Access Control Lists» (páginas 22 a 24). Ya lo leíste para la clase 9. Ahora buscá dos cosas: qué permite la `x` en una carpeta, sola y **junto con la `w`**, y qué hace `chmod 600` con cada clase de cuentas.
2. Armá el caso. Tenés que ver un número distinto de 0 en la primera línea: root se saltea los permisos, y con esa cuenta el ejercicio no sale. Si da 0, usá otra cuenta o hacelo en papel.

   ```sh
   id -u
   cd "$(mktemp -d)"
   mkdir fichas archivo
   echo 'Luna, vacuna 14/11' > fichas/luna.txt
   chmod 444 fichas/luna.txt
   chmod 600 archivo
   ls -l
   ```

3. Caso ficticio. En una veterinaria quieren pasar la ficha de Luna a la carpeta `archivo`. **Antes de correr**, escribí si va a andar cada comando y por qué. Corrélos en orden:

   | Caso | Comando |
   | --- | --- |
   | a | `mv fichas/luna.txt archivo/; echo "salida: $?"` |
   | b | `chmod 644 fichas/luna.txt`, y otra vez el `mv` de `a` |
   | c | `chmod 444 fichas/luna.txt` y `chmod u+x archivo`, y otra vez el `mv` |
   | d | `echo 'refuerzo 14/12' >> archivo/luna.txt; echo "salida: $?"` |
   | e | `chmod 500 archivo; rm -f archivo/luna.txt; echo "salida: $?"` |

4. Explicá por qué falla `a`, con la frase del libro que lo sostiene. Alguien dice: «Falla porque la ficha es de solo lectura». ¿Qué caso lo refuta, y por qué `c` no alcanzaría si no hubieras devuelto el 444?
5. ¿Qué parte de tu explicación **no** está en §39.16? Buscá dos reglas que hayas usado y que el apartado no dice.

Para borrar todo, desde la misma terminal: `chmod 700 archivo` y después `rm -r fichas archivo`.

**Para retomar:** guardá la tabla y tu explicación.

## 2. ¿De qué unidad es? (45 min)

**Sin ayuda.** Diez casos ficticios, mezclados a propósito. Para cada uno, **en este orden**:

1. escribí de qué unidad es: la máquina, procesos, archivos y scripts, o el servidor;
2. escribí qué lo decidió, en media línea;
3. resolvelo en dos o tres frases;
4. poné cuánta confianza tenés, de 1 a 5.

Son unos cuatro minutos por caso. Si pasás de cinco, anotá dónde te trabaste y seguí. No abras la solución hasta terminar los diez.

**A.** En una heladería se abren dos veces el mismo programa, uno en cada caja. Cada uno suma sus ventas en una variable global, `total`. Al cierre, cada caja vendió 10 y las dos muestran 10. La dueña esperaba 20. Pasa todos los días igual. Un vecino dice: «Es una race condition, dos que suman a la vez y se pisan». ¿Tiene razón?

**B.** Con la caché de la clase 2, de 10 líneas y vacía al empezar, un programa lee 20 veces, alternados, los buzones 12 y 42: 12, 42, 12, 42… Son 40 lecturas. No cuentes las instrucciones. ¿En cuántas hay un hit? Con 4 ciclos para la caché y 100 para la memoria, ¿cuál es el tiempo medio? Alguien propone una caché con más líneas «porque esta se llena». ¿Se llena? ¿Qué pasa si el segundo dato va al buzón 43?

**C.** En un estudio de fotos, el disco está casi lleno. Borran `boda.mov`, de 6 GB, y `df` no baja. Ningún proceso lo tiene abierto. Antes de borrarlo, `ls -l` mostraba esto:

```text
-rw-r--r-- 2 lara lara 6442450944 Nov 12 18:20 boda.mov
```

¿Dónde están los 6 GB?

**D.** En una cooperativa, Sonia edita el sitio en `sites-available/coop`. `nginx -t` pasa, `reload` no da error, y la página sigue publicando la carpeta anterior. `ls -l /etc/nginx/sites-enabled` muestra:

```text
-rw-r--r-- 1 root root 74 Nov  3 09:12 coop
```

¿Por qué no cambia, y qué hacés?

**E.** Un programa que arma recibos «se colgó». `strace` muestra una sola línea y queda ahí, sin terminarla:

```text
read(0, 
```

`ps` dice que está en `S`. ¿Está colgado? ¿Qué está esperando?

**F.** Un programa necesita algo que solo tiene un kernel más nuevo que el de la máquina virtual. Alguien cambia la imagen del contenedor de `debian:bookworm`, que es Debian 12, a `debian:trixie`, que es Debian 13. Adentro, `/etc/os-release` ahora dice 13 y `uname -r` muestra lo mismo que antes. ¿Qué cambió, qué no, y qué hay que actualizar?

**G.** En la computadora del hombrecito, el buzón 20 guarda un precio, 150. Quien escribió el programa quería sumarle 10 y puso `520`, `110`, `902`, `000`. El buzón 10 contiene `003`. ¿Qué sale, y cómo se corrige?

**H.** Un script publica un menú con `mv menu-nuevo.txt menu.txt || exit 1`. La primera corrida sale con 0. La segunda, enseguida, sale con 1: `menu-nuevo.txt` no existe. `menu.txt` está bien. ¿Hay que reparar la máquina? ¿Y el script?

**I.** En una panadería con Windows, `Get-Process -Name horno` muestra dos filas. Con una sesión elevada, las rutas son `C:\Panaderia\horno.exe` y `C:\Users\Public\horno.exe`. ¿Qué podés afirmar, y qué no?

**J.** Una computadora con 8 GB se arrastra **entera** mientras corre una máquina virtual con 7 GB de memoria base: también el navegador de afuera. Adentro, `free -m` dice que quedan 5 GB disponibles. «Memoria sobra, es la CPU», dice alguien, y quiere darle más CPU virtuales. ¿Qué está pasando?

Cuando termines, compará con la solución y armá una lista: los casos en los que te equivocaste, los que acertaste con confianza 1 o 2, y la clase que la solución nombra para cada uno. **Volvé a esas clases y rehacé esos casos otro día**, sin mirar. Anotá la fecha.

**Para retomar:** guardá las diez respuestas y esa lista.

## 3. La página del lunes (50 min)

**Sin ayuda y sin conexión.** En papel, para todas las vías. Caso ficticio. Un vivero tiene un servidor en una máquina virtual con Debian. Cada mañana, Nilda corre `riego.sh` con el día, y la página muestra a qué hora se riega qué. Hoy es jueves 19 de noviembre, y la página sigue en el lunes.

El script, en `/home/nilda`:

```bash
#!/bin/bash
# riego.sh: arma los turnos de riego de un día y los publica.
# Uso: riego.sh DIA
dia="$1"
grep "^$dia " /srv/vivero/turnos.txt > publico/riego.txt
echo "publicado: $dia"
```

nginx publica `/srv/vivero/publico` en `127.0.0.1:8090`. Lo que sigue son **salidas preparadas** para el caso: no salieron de una máquina con Debian. Se sacaron una atrás de la otra, con la cuenta `nilda`.

```text
$ curl -i http://127.0.0.1:8090/riego.txt
HTTP/1.1 200 OK
(recortado)

lunes helechos 8 h
$ pwd
/home/nilda
$ ./riego.sh jueves; echo "salida: $?"
publicado: jueves
salida: 0
$ curl -s http://127.0.0.1:8090/riego.txt
lunes helechos 8 h
$ cat /srv/vivero/turnos.txt
lunes helechos 8 h
martes rosales 8 h
jueves cactus 9 h
$ ls -l /home/nilda/publico /srv/vivero/publico
/home/nilda/publico:
total 4
-rw-r--r-- 1 nilda nilda 18 Nov 19 08:05 riego.txt

/srv/vivero/publico:
total 4
-rw-r--r-- 1 root root 19 Nov 16 08:02 riego.txt
$ ls -ld /srv/vivero/publico
drwxr-xr-x 2 nilda nilda 4096 Nov 16 08:02 /srv/vivero/publico
$ systemctl is-active nginx; systemctl is-enabled nginx
active
enabled
$ ls -l /etc/nginx/sites-available /etc/nginx/sites-enabled
/etc/nginx/sites-available:
total 4
-rw-r--r-- 1 root root 68 Nov 12 10:05 vivero

/etc/nginx/sites-enabled:
total 0
lrwxrwxrwx 1 root root 38 Nov 12 10:05 vivero -> /etc/nginx/sites-available/vivero.conf
$ free -m
               total        used        free      shared  buff/cache   available
Mem:             961         312         120           1         640         649
Swap:              0           0           0
$ ps -L -o pid,ppid,lwp,nlwp,stat,cmd -C sensores
    PID    PPID     LWP NLWP STAT CMD
    702       1     702    4 Ssl  /usr/local/bin/sensores
    702       1     715    4 Ssl  /usr/local/bin/sensores
    702       1     716    4 Ssl  /usr/local/bin/sensores
    702       1     717    4 Ssl  /usr/local/bin/sensores
```

`sensores` es otro programa del vivero, que mide la humedad. Un compañero de Nilda miró la pantalla y propone cuatro arreglos:

1. «Reiniciá la máquina, así se actualiza la página.»
2. «Le falta memoria. Dale el doble.»
3. «Hay cuatro copias de `sensores` trabadas. Cerrá tres.»
4. «Corré `sudo ./riego.sh jueves` ahí mismo, donde estás.»

Entregá:

1. **Por qué la página muestra el lunes.** Qué línea de las salidas lo prueba.
2. **La cadena.** Nilda corrige solo lo que encontraste en el punto 1 y vuelve a correrlo. Predecí el mensaje, el código y qué muestra la página. ¿Qué otras cosas hay que corregir para que el jueves se publique y para que el script avise si no pudo?
3. **Lo que todavía no falló.** Hay un problema que hoy no se nota. Cuál es, cuándo se va a notar y qué comando lo mostraría hoy, sin riesgo.
4. **Un dictamen de los cuatro arreglos:** qué pasaría de verdad con cada uno.
5. **La reparación**, en orden, con los comandos y el script corregido. Al lado de cada paso, qué esperás ver.
6. **Lo que estas salidas no prueban.** Dos cosas, por lo menos.

Si a los 50 minutos no terminaste, anotá qué te falta y seguí otro día. Lo que no puede faltar es el diagnóstico: los puntos 1 a 3.

**Para retomar:** guardá tu diagnóstico antes de abrir la solución. Si querés probar tu script, copialo a una carpeta temporal y cambiá `/srv/vivero` por esa carpeta. No hace falta `sudo`.

## 4. El oral, con reloj (60 min)

En el oral te toman parte de un desafío con una instancia que no viste. **Este ensayo no usa un desafío:** la instancia sale de tu propio servidor, roto por un script que no te dice qué rompió.

### Prepará la instancia (25 min)

Trabajá en `~/montaje`, donde guardaste los scripts del servidor y el imitador de la clase 15. Hacen falta `2-sitio.sh`, `3-servicio.sh` y el imitador en `/tmp/imita`, con sus tres nombres. Si te faltan o los cambiaste mucho, usá los de la solución de la clase 14 y el imitador de la práctica de la 15.

`armar.sh` deja un servidor sano en una carpeta. Copialo tal cual:

```bash
#!/bin/bash
# armar.sh: deja en una carpeta el servidor de precios andando, para romperlo.
# Uso: armar.sh CARPETA   (tiene que empezar con /tmp/ y no existir)
if [[ "$1" != /tmp/?* ]] || [[ "$1" == *..* ]] || [ -e "$1" ]; then
  echo "Uso: $0 CARPETA (empieza con /tmp/ y todavía no existe)" >&2
  exit 2
fi
aqui="$(dirname "$0")"
mkdir -p "$1/etc/nginx/sites-available" "$1/etc/nginx/sites-enabled" \
  "$1/srv/ferreteria/precios" || exit 1
echo "martillo 9800" > "$1/srv/ferreteria/precios/lista.txt" || exit 1
chmod 755 "$1" "$1/srv" "$1/srv/ferreteria/precios" || exit 1
chmod 751 "$1/srv/ferreteria" || exit 1
chmod 644 "$1/srv/ferreteria/precios/lista.txt" || exit 1
"$aqui/2-sitio.sh" "$1" 8080 || exit 1
echo "listo: $1"
```

`romper.sh` cambia **una** cosa al azar:

```bash
#!/bin/bash
# romper.sh: rompe UNA cosa del servidor de precios y no dice cuál.
# Uso: romper.sh RAIZ PUERTO [NUMERO]   (los mismos RAIZ y PUERTO que en 2-sitio.sh)
# Guarda el número en rotura.txt, al lado de este script. Con / solo corre en una máquina virtual.

if [ "$#" -lt 2 ] || [ "$#" -gt 3 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO [NUMERO] (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
numero="${3:-$((RANDOM % 8 + 1))}"
if [[ "$puerto" == *[!0-9]* ]] || [[ "$numero" != [1-8] ]]; then
  echo "$0: el puerto son cifras, y NUMERO va de 1 a 8" >&2
  exit 2
fi
if [ "$raiz/" -ef / ]; then raiz=""; fi
if [ -z "$raiz" ] && { ! systemd-detect-virt --vm --quiet ||
  systemd-detect-virt --container --quiet; }; then
  echo "$0: con / solo corre en una máquina virtual. No cambié nada." >&2
  exit 1
fi

nota="$(dirname "$0")/rotura.txt"
if [ -e "$nota" ]; then
  echo "$0: ya hay una rotura anotada en rotura.txt. No cambié nada." >&2
  exit 1
fi
datos="$raiz/srv/ferreteria/precios"
sitio="$raiz/etc/nginx/sites-available/ferreteria"
activos="$raiz/etc/nginx/sites-enabled"
if [ ! -f "$datos/lista.txt" ] || [ ! -f "$sitio" ] || [ ! -L "$activos/ferreteria" ] ||
  ! grep -q "listen 127.0.0.1:$puerto;" "$sitio"; then
  echo "$0: el servidor no está como lo deja la hoja. No cambié nada." >&2
  exit 1
fi

# cambiar VIEJO NUEVO: reemplaza un texto en el archivo del sitio
cambiar() {
  grep -qF "$1" "$sitio" && nuevo="$(sed "s|$1|$2|" "$sitio")" && echo "$nuevo" > "$sitio"
}
echo "$numero" > "$nota" || exit 1
case "$numero" in
  1) chmod 700 "$datos" ;;
  2) chmod 600 "$datos/lista.txt" ;;
  3) mv "$datos/lista.txt" "$datos/lista-nueva.txt" ;;
  4) cambiar "root /srv/ferreteria/precios;" "root /srv/ferreteria;" ;;
  5) cambiar "127.0.0.1:$puerto;" "127.0.0.1:$((puerto + 1));" ;;
  6) cambiar "127.0.0.1:$puerto;" "127.0.0.2:$puerto;" ;;
  7) echo "martillo 7300" > "$datos/lista.txt" ;;
  8) mkdir -p "$raiz/srv/alquileres" && chmod 755 "$raiz/srv/alquileres" &&
    echo "martillo 6900" > "$raiz/srv/alquileres/lista.txt" &&
    chmod 644 "$raiz/srv/alquileres/lista.txt" &&
    echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/alquileres;
}" > "$activos/alquileres" ;;
esac || {
  rm -f "$nota"
  echo "$0: no pude terminar. Empezá con otra instancia." >&2
  exit 1
}
echo "listo: rompí una cosa. No abras rotura.txt todavía"
```

Dales permiso de ejecución con `chmod u+x armar.sh romper.sh`.

**Antes de correrlo, leé los ocho casos** y predecí qué mostraría `3-servicio.sh` con cada uno: un 403, un 404, que nadie contesta (el código 7 de `curl`) o `listo` con un contenido que no es. Vas a ver que ningún síntoma es de un solo caso. Para cada síntoma, escribí **un comando que separe** sus causas. Esa tabla es tu preparación: en el ensayo no la vas a mirar.

Después, armá y rompé:

```sh
./armar.sh /tmp/oral
./romper.sh /tmp/oral 8080
```

### El ensayo (25 min, con reloj)

Poné un reloj y hablá **en voz alta**, aunque no haya nadie. Si no hablás, o ahora no podés hacerlo en voz alta, usá tu forma de comunicarte: señas, un lector de texto o escribir de corrido, con el mismo reloj y sin volver atrás a corregir. Si hay alguien, dale la lista de más abajo: pregunta «¿por qué?» y «¿qué te haría cambiar de idea?», y no ayuda.

1. **Resolver (10 min).** Corré esto y decí qué ves:

   ```sh
   OTRA=/tmp/oral PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
   OTRA=/tmp/oral PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt; echo "salida: $?"
   ```

   La lista buena es `martillo 9800`. Nombrá **dos causas posibles antes de mirar otra cosa**, elegí la prueba que las separa, encontrá la causa, reparala y volvé a correr las dos líneas.
2. **Explicar (4 min).** Tirá una moneda dos veces: cara y cara, por qué `127.0.0.1` y no `0.0.0.0`; cara y ceca, por qué los scripts no crean la lista; ceca y cara, por qué cada paso corta si falla; ceca y ceca, por qué hacía falta probar en una máquina nueva.
3. **Predecir y comprobar (6 min).** Sobre la carpeta ya reparada, elegí un cambio, decí qué va a pasar en el 3 y en el pedido, y recién después hacelo:
   - correr `./2-sitio.sh /tmp/oral 9090` y pedir la lista en 8080 **sin** correr el 3; después, correr el 3 con 9090 y pedirla en los dos puertos;
   - `chmod 640` a `lista.txt`;
   - `chmod 711` a `precios`.
4. **De otros tramos (5 min).** El oral incluye preguntas de dos tramos anteriores. Si en los tuyos viste otras cosas, cambialas:
   - *Programación.* `n = 3`, y después `mientras n > 0: mostrar n; n = n - 2`. ¿Qué muestra? ¿Qué cambia si la condición es `n != 0`?
   - *Introducción a la seguridad.* Tu servidor publicó durante una hora la lista de otro. ¿Se afectó la confidencialidad, la integridad o la disponibilidad? ¿Qué dato te falta para contestar mejor?

**En papel:** en lugar del punto 1, usá esta instancia. Tapá todo y destapá de a una salida, **en el orden que elijas**, después de decir qué esperás. Son salidas de una prueba propia con el imitador; la carpeta se muestra como `/tmp/oral`.

| Pedido | Comando | Salida |
| --- | --- | --- |
| Síntoma | Las dos líneas del punto 1 | `curl: (22) The requested URL returned error: 404`, y `salida: 1` en el 3 |
| 1 | `ls -l` de `precios` | `-rw-r--r--`, `lista.txt` |
| 2 | `cat` de `lista.txt` | `martillo 9800` |
| 3 | `ls -ld` de `srv`, `ferreteria` y `precios` | `drwxr-xr-x`, `drwxr-x--x`, `drwxr-xr-x` |
| 4 | `cat` del sitio | `listen 127.0.0.1:8080;` y `root /srv/ferreteria;` |
| 5 | `ls` de `sites-enabled` | `ferreteria` |

En el punto 3, elegí un cambio, predecí y comprobá con la solución.

### Comparate (10 min)

Apenas termines, sin volver a mirar, escribí en cinco líneas lo que dijiste. Si lo hiciste por escrito, marcá esas cinco ideas en tu texto. Después marcá cada casilla **solo si podés copiar al lado la frase tuya que la cumple**:

- [ ] Dije el síntoma con el mensaje y el código, no con «no anda».
- [ ] Nombré dos causas antes de buscar.
- [ ] La prueba que elegí daba distinto según la causa.
- [ ] Cambié una sola cosa.
- [ ] Repetí las mismas dos líneas después de reparar, y miré el contenido.
- [ ] Mi explicación dice qué pasaría con la otra opción.
- [ ] Mi predicción podía salir mal.
- [ ] Dije algo que mi prueba no muestra.
- [ ] Contesté las dos preguntas de otros tramos.

Ahora sí, abrí `rotura.txt` (en papel, la solución) y compará el número con la causa que diste. Si te quedaron dos casillas sin marcar o la causa era otra, borrá la carpeta y el número con `rm -r /tmp/oral` y `rm -f rotura.txt`, armá otra instancia **otro día** y repetí.

**Esto es un ensayo.** No reemplaza la evaluación, donde otra persona repregunta sobre algo que no preparaste, ni a quienes revisan el proyecto: dos pares y quien mantiene el camino. Una lista propia puede marcar de más. Lo que te dice es si estás para pedir el oral.

**Para aprobar el tramo también cuentan los desafíos.** Un desafío es un problema sin pasos ni pistas, que muestra si dominás una unidad. El plan prevé tres, además del proyecto, de la práctica en vivo y del oral, que toma parte de uno de esos desafíos. No hay ninguno publicado: hoy nadie puede aprobar todavía el tramo. El ensayo y el proyecto los podés preparar igual.

### En tu máquina virtual (aparte, unos 30 minutos)

**Esta parte no se corrió en Debian 13 con nginx y systemd.** Si tu salida es otra, vale la tuya: anotala. Se parece más a la evaluación, que es en una máquina virtual sin conexión.

1. Comprobá que el servidor anda y **guardá afuera una copia de la lista**: el caso 7 la pisa. Apagá la máquina, sacá una snapshot, un estado al que se puede volver, y desconectá el cable de red en su configuración.
2. Encendela. Si quedó un `rotura.txt` del ensayo en la carpeta, borralo antes. Corré `sudo ./romper.sh / 8080`. Con `/`, se niega si no está en una máquina virtual o si está en un contenedor. Si tu servidor usa otras rutas, cambiá las tres variables del medio (`datos`, `sitio` y `activos`) y los textos con `/srv/ferreteria`, y corré antes `bash -n romper.sh`, que revisa que esté bien escrito.
3. Hacé el ensayo con `sudo ./3-servicio.sh 8080` y `curl`, sin el imitador. Tenés además `sudo nginx -t`, `ss -ltn` y `/var/log/nginx/error.log`.
4. Si a los 30 minutos no salió, anotá hasta dónde llegaste. Para volver atrás, la snapshot. Después, conectá de nuevo el cable.

**Para retomar:** guardá tus cinco líneas, la lista marcada y el número.

## 5. Listo para publicar (30 min)

1. **Elegí qué entra.** Hacé la lista de los archivos de tu proyecto: los scripts, la hoja, un `README.md` que diga qué es y por dónde empezar, y el informe de verificación. Todo lo demás queda afuera.
2. **Copialos a una carpeta nueva y vacía**, por ejemplo `~/publicar`. No copies la carpeta de trabajo entera ni su `.git`.
3. **Escribí el informe.** Una fila por resultado, con las cuatro columnas de la lectura 3. Poné también las filas que faltan correr. Si tuviste ayuda, agregá qué pediste, qué descartaste y por qué, y cómo comprobaste lo que aceptaste.
4. **Buscá tus datos.** Guardá este script fuera de `~/publicar` y dale `chmod u+x`:

   ```bash
   #!/bin/bash
   # revisar-antes.sh: busca en una carpeta lo que no conviene publicar. Solo lee.
   # Uso: revisar-antes.sh CARPETA [PALABRA...]   (tus nombres, el de tu equipo, tu usuario)
   # Sale con 1 si encontró algo para mirar, 0 si no encontró nada, 2 si no pudo revisar.
   if [ "$#" -lt 1 ] || [ ! -d "$1" ]; then
     echo "Uso: $0 CARPETA [PALABRA...]" >&2
     exit 2
   fi
   carpeta="${1%/}/"
   shift
   hallazgos=0
   # buscar QUÉ PATRÓN: muestra archivo y línea de cada coincidencia
   buscar() {
     salida="$(grep -rnIiE -e "$2" "$carpeta")"
     codigo=$?
     if [ "$codigo" -gt 1 ]; then
       echo "$0: no pude leer todo. No tomes esto como revisado." >&2
       exit 2
     fi
     if [ "$codigo" -eq 0 ]; then
       echo "== $1"
       echo "$salida"
       hallazgos=1
     fi
   }
   buscar "claves" 'PRIVATE KEY|passw|contraseña|clave|token|secret|api_?key'
   buscar "correos" '[a-z0-9._%+-]+@[a-z0-9-]+\.[a-z]'
   buscar "direcciones de red" '([0-9]{1,3}\.){3}[0-9]{1,3}'
   buscar "carpetas personales" '/(home|Users)/[a-z]'
   for palabra in "$@"; do
     [ -n "$palabra" ] && buscar "palabra: $palabra" "$palabra"
   done
   if [ "$hallazgos" -eq 0 ]; then
     echo "no encontré nada con estos patrones"
   fi
   exit "$hallazgos"
   ```

   Antes de correrlo, escribí qué va a encontrar. Después: `./revisar-antes.sh ~/publicar "$(hostname)" "$(id -un)" TU-APELLIDO`. Mirá cada línea y decidí: se saca, se reemplaza o se queda. `127.0.0.1` va a aparecer y se queda.
5. **Probá el buscador.** Agregá a propósito un archivo con `192.168.77.5` y uno con una dirección postal inventada. ¿Cuál encuentra? Borrá los dos.
6. **Leé cada archivo, entero.** El script mira lo que hay adentro de los archivos de texto. No mira los nombres de los archivos ni las imágenes. Anotá algo que el script no podía encontrar.
7. Si vas a usar git, mirá con qué nombre y correo firma, con `git config user.name` y `git config user.email`: quedan en cada versión y son públicos. Decidí si querés que sean esos.

**Publicarlo es otro paso, y es tuyo.** Hacelo cuando la lista esté vacía de cosas para decidir.

**Para retomar:** guardá la lista de archivos, el informe y lo que decidiste con cada hallazgo.

> **Fuente:** [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, §39.16: sin licencia abierta, solo se enlaza. Que `systemd-detect-virt` salga con 0 en una máquina virtual, con `--vm`, y en un contenedor, con `--container`, de [systemd-detect-virt(1)](https://manpages.debian.org/trixie/systemd/systemd-detect-virt.1.en.html); las columnas de `free`, de [free(1)](https://manpages.debian.org/trixie/procps/free.1.en.html). Qué pide la evaluación, del plan del tramo. Los casos, los scripts y las salidas son propios.
