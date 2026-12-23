# El mismo montaje, en otra máquina

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de la clase, `man bash`, `man find` y tus notas de las clases 13 y 14. Sirve para buscar cómo se escribe algo, no para que te den el diagnóstico hecho. En el tramo 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no.

**Dónde trabajar.** Anotá cuál elegiste:

- **En una carpeta:** cualquier terminal con Bash, en Linux, en macOS o en Windows con [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). La segunda máquina es una carpeta, `/tmp/otra`. Se hacen los cinco tramos completos, sin máquina virtual y sin `sudo`. Instalar WSL pide permisos de administrador; si no los tenés, usá la vía en papel.
- **En una carpeta y en una segunda máquina virtual:** lo mismo, y al final la parte «En la segunda máquina virtual». Suma unos 90 minutos, casi todos de instalar Debian, sin contar el tiempo de escribir los scripts si no tenés cómo pasarlos; es una estimación, no una medición. Podés dejarla para otro día.
- **En papel:** escribís las predicciones, los scripts y la hoja a mano, y donde dice «corré» comparás con las salidas de la solución. Los tramos 4 y 5 traen sus registros y se hacen enteros en papel. Anotá «predicho», no «ejecutado».

**Con qué empezás.** Con `1-paquetes.sh`, `2-sitio.sh`, `3-servicio.sh` y `ORDEN.md`, de la clase 14, en `~/montaje`. Si te faltan o los tuyos dan otros mensajes, usá los de la solución de esa clase: las salidas de esta son de ellos. No los cambies.

**La regla del ensayo.** Todo lo que está fuera de la parte «En la segunda máquina virtual» se corre **sin `sudo` y con `/tmp/otra`, nunca con `/`**. `1-paquetes.sh` no se ensaya, y `3-servicio.sh` se corre siempre con el imitador del tramo 2 adelante.

**Si algo falla y no era lo que decía tu predicción, no sigas.** Anotá el comando, el código y el mensaje. Para empezar de nuevo: `rm -r /tmp/otra`, con la ruta escrita entera, y otra vez los pasos.

**Si la hacés en dos sesiones,** cortá después del tramo 2, o después del 3 si preferís terminar de una vez todo lo que va en la terminal.

## 1. Qué dice un código (25 min)

1. **Antes de abrir nada**, escribí de memoria qué guarda `$?`, qué quiere decir un 0 y cuándo cambia.
2. En [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester, en inglés, buscá en «Shell Scripting» el párrafo que empieza con «Commands will often return output» y los seis ejemplos con `true` y `false` que siguen. ¿Para qué dice que sirve el código, además de mirarlo? ¿En cuáles de los seis ejemplos el segundo comando corre sin mirar cómo terminó el primero?
3. **La tabla, antes de probar.** Para cada comando, qué mensaje esperás, qué número va a mostrar `salida:` y si corrió alguna línea del script. `/tmp/nada` no existe: no la crees.

   | Caso | Comando, desde `~/montaje` |
   | --- | --- |
   | a | `./2-sitio.sh /tmp/nada 8080; echo "salida: $?"` |
   | b | `./2-sitio.sh /tmp/nada; echo "salida: $?"` |
   | c | `./2-sito.sh /tmp/nada 8080; echo "salida: $?"`, con el nombre mal escrito |
   | d | Antes, `cp 2-sitio.sh copia.sh` y `chmod a-x copia.sh`. Después, `./copia.sh /tmp/nada 8080; echo "salida: $?"` |
   | e | `./2-sitio.sh /tmp/nada 8080; echo "sigue"; echo "salida: $?"` |
   | f | `./2-sitio.sh /tmp/nada 8080 && echo "sigue"; echo "salida: $?"` |

4. Comprobá cada fila y borrá `copia.sh`. ¿En cuál el número miente si lo leés como «el resultado del 2»?
5. Esta salida es de una prueba propia, en una máquina sin nginx: `./3-servicio.sh: line 17: nginx: command not found`, y el script salió con 1. ¿Por qué 1 y no 127? ¿Qué parte de la salida dice en qué paso falló?

**Para retomar:** guardá la tabla.

## 2. La otra máquina, en una carpeta (50 min)

**Una máquina recién instalada** tiene `/etc` y `/srv`, y nada de Marta:

```sh
mkdir -p /tmp/otra/etc /tmp/otra/srv
chmod 755 /tmp/otra /tmp/otra/srv
```

**El imitador.** Los dobles de la clase 14 contestaban siempre que sí. Acá hace falta algo que mire la carpeta. Creá `/tmp/imita` y guardá este archivo como `/tmp/imita/nginx`. Copialo tal cual. No hace falta escribirlo a mano ni entender cómo está hecho por dentro: alcanza con las cuatro cosas que se explican abajo.

```bash
#!/bin/bash
# Imita unas pocas respuestas de nginx, systemctl y curl sobre la carpeta $OTRA.
# Guardalo tres veces, con esos tres nombres. No es nginx: no comprueba la sintaxis.
nombre="$(basename "$0")"
if [ ! -d "$OTRA/etc/nginx/sites-enabled" ]; then
  echo "$nombre: en OTRA=$OTRA no hay etc/nginx/sites-enabled" >&2
  exit 1
fi
if [ "$nombre" != curl ]; then
  echo "[$nombre $*]"
  # Recargar: copiar lo escrito, en orden alfabético, a lo cargado
  if [ "$1" = reload-or-restart ]; then
    cat "$OTRA"/etc/nginx/sites-enabled/* > "$OTRA/cargado" || exit 1
  fi
  exit 0
fi

# curl: el último argumento es la dirección, http://127.0.0.1:PUERTO/ARCHIVO
direccion="${!#}"
resto="${direccion#http://127.0.0.1:}"
puerto="${resto%%/*}"
# La carpeta que publica el primer sitio cargado con ese puerto
carpeta="$(awk -v busco="127.0.0.1:$puerto;" '
  $1 == "listen" { es = ($2 == busco) }
  $1 == "root" && es { sub(";", "", $2); print $2; exit }' "$OTRA/cargado" 2>/dev/null)"
if [ -z "$carpeta" ]; then
  echo "curl: (7) Failed to connect to 127.0.0.1 port $puerto" >&2
  exit 7
fi
error() {
  echo "curl: (22) The requested URL returned error: $1" >&2
  exit 22
}
# El camino, carpeta por carpeta, con los permisos de las demás cuentas
ruta="$OTRA"
IFS=/ read -r -a partes <<< "${carpeta#/}/${resto#*/}"
for parte in "${partes[@]}"; do
  [ -d "$ruta" ] && [ "$ruta" != "$OTRA" ] &&
    [ -z "$(find "$ruta" -prune -perm -001)" ] && error 403
  ruta="$ruta/$parte"
  [ -e "$ruta" ] || error 404
done
[ -n "$(find "$ruta" -prune -perm -004)" ] || error 403
case " $* " in *" -o /dev/null "*) ;; *) cat "$ruta" ;; esac
```

Dale permiso de ejecución y copialo con los otros dos nombres:

```sh
chmod u+x /tmp/imita/nginx
cp /tmp/imita/nginx /tmp/imita/systemctl
cp /tmp/imita/nginx /tmp/imita/curl
```

Imita cuatro cosas de la clase 13 y de la lectura 3: lo escrito se carga al recargar; con dos sitios en el mismo puerto contesta el primero por orden alfabético; si falta el archivo, un 404, y si las demás cuentas no pueden llegar a él, un 403. **No es nginx:** no comprueba la sintaxis, no avisa de nada y no abre ningún puerto. Además contesta en el acto; el `curl` de verdad, como lo llama el 3, insiste unos segundos si nadie contesta en el puerto. Se usa así, en la misma línea:

```sh
OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
OTRA=/tmp/otra PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt; echo "salida: $?"
```

**La tabla, antes de probar.** Una fila por caso y cuatro columnas: qué script corta y con qué mensaje, con qué código, **cuál es la causa** y dónde la corregirías. Los casos van en orden, uno atrás del otro, siempre con el puerto 8080:

| Caso | Preparación | Qué corrés |
| --- | --- | --- |
| a | La máquina recién creada | El 2 |
| b | `(umask 077; mkdir -p /tmp/otra/srv/ferreteria/precios)` | El 2 |
| c | Lo que dejaría instalado el paquete de nginx: los comandos están abajo | El 3, **antes** que el 2 |
| d | Nada más | El 2 y después el 3 |
| e | `(umask 077; echo "martillo 9800" > /tmp/otra/srv/ferreteria/precios/lista.txt)` | El 3 |
| f | `chmod 751` a `ferreteria`, `chmod 755` a `precios` y `chmod 644` a `lista.txt` | El 3, y después el pedido con `curl` |
| g | Otro sitio que ya estaba: los comandos están abajo | El 2, el 3 y el pedido con `curl` |

`umask` decide qué permisos **no** recibe lo que se crea, como en la clase 9. Con 077, el grupo y las demás cuentas no reciben ninguno: hay máquinas configuradas así. Los paréntesis hacen que valga solo para ese comando.

Para el caso `c`:

```sh
mkdir -p /tmp/otra/etc/nginx/sites-available /tmp/otra/etc/nginx/sites-enabled
echo "server {
    listen 80;
    root /var/www/html;
}" > /tmp/otra/etc/nginx/sites-available/default
ln -s /tmp/otra/etc/nginx/sites-available/default /tmp/otra/etc/nginx/sites-enabled/default
```

Para el caso `g`:

```sh
mkdir -p /tmp/otra/srv/agenda
echo "lunes 9 h" > /tmp/otra/srv/agenda/lista.txt
chmod 755 /tmp/otra/srv/agenda
chmod 644 /tmp/otra/srv/agenda/lista.txt
echo "server {
    listen 127.0.0.1:8080;
    root /srv/agenda;
}" > /tmp/otra/etc/nginx/sites-available/agenda
ln -s /tmp/otra/etc/nginx/sites-available/agenda /tmp/otra/etc/nginx/sites-enabled/agenda
```

1. Completá la tabla entera y después comprobá cada fila.
2. En los casos `d` y `e` el código y el mensaje son los mismos. ¿También la causa? ¿Qué mirarías para distinguirlos?
3. En el caso `g`, ¿qué código dio el 3? Escribí qué comprobó y qué no.
4. Compará tu `ORDEN.md` con la tabla. Marcá qué casos avisaba y cuáles no, y en cuáles avisaba **sin decir cómo**.

**Para retomar:** guardá la tabla con predicciones y resultados, y una copia del imitador en `~/montaje`. Al reiniciar, `/tmp` puede quedar vacía. Si pasó, volvé a crear la máquina y repetí en orden las preparaciones de `b` a `g` y, después de la de `c`, el 2.

## 3. Corregir y empezar de cero (50 min)

1. **Escribí `~/montaje/0-requisitos.sh`.** Mira lo que los otros tres necesitan y ninguno crea. Tiene que cumplir esto:
   - recibe `RAIZ` y `PUERTO`, y los comprueba igual que el 2: si están mal, sale con 2;
   - **no cambia nada**;
   - comprueba que `lista.txt` exista en `srv/ferreteria/precios`, bajo la raíz; que las demás cuentas puedan pasar por `srv`, `ferreteria` y `precios`, y que puedan leer la lista;
   - comprueba que ningún otro archivo de `sites-enabled` nombre `127.0.0.1:PUERTO`;
   - si falta algo, lo dice en la salida de errores, sigue mirando el resto y al final sale con 1. Si no encontró faltas, lo dice y sale con 0.

   No hace falta que encuentre un puerto ocupado por **otro programa**: mira archivos, no puertos abiertos. Anotá en la hoja cómo lo comprobarías la primera vez.

   Pistas. `find "$ruta" -prune -perm -001` escribe la ruta si las demás cuentas tienen la `x`, y nada si no la tienen; con `-004`, lo mismo para la `r`. `-prune` evita que entre en la carpeta. `for otro in "$activos"/*` recorre los archivos de una carpeta. Controlalo con `bash -n` y dale `chmod u+x`.
2. **Probalo sobre `/tmp/otra` como quedó** en el caso `g`: ¿qué tiene que decir? Después cambiá una cosa por vez, volviendo cada una a su lugar antes de seguir: sacá `agenda` de `sites-enabled`; poné `precios` en 700; poné la lista en 600; mové la lista a otro lado. Anotá antes qué falta va a nombrar. Probá también un puerto vacío y uno con un espacio adelante.
3. **Corregí `ORDEN.md`.** Tiene que poder seguirla alguien que nunca vio la primera máquina: cómo llegan los scripts y con qué permiso; con qué comandos se dejan la carpeta, la lista y sus permisos; cuándo se corre el 0; y qué mirar al final para saber que la lista es la de Marta. Lo que es de la máquina virtual y no probaste, marcalo.
4. **Empezá de cero.** `rm -r /tmp/otra`, y otra vez la máquina recién instalada. Seguí solo la parte del ensayo de tu hoja. En lugar del 1, los comandos del caso `c`. Vale si los demás salen con 0, el pedido entrega la lista de prueba, `martillo 9800`, y **no hiciste nada que no estuviera escrito**. Si tuviste que hacerlo, agregalo y empezá otra vez.
5. **Compará las dos máquinas.** Sacá el hash del archivo del sitio en `/tmp/otra` con `sha256sum`, o `shasum -a 256` en macOS, y comparalo con el del ensayo de la clase 14 o con el que figura en la clase 13, `a3dba4b84748`. ¿Qué prueba que coincidan? ¿Qué no?

**Para retomar:** guardá los cuatro scripts y la hoja, con una copia fuera de `/tmp`.

## 4. Dos máquinas que no son iguales (30 min)

En papel, para todas las vías. Caso ficticio. El sobrino terminó de montar la segunda máquina, `ferreteria-2`. **Registro de ejemplo**, armado para el caso con la documentación y el contenido de los paquetes de Debian 13. Ninguna de estas líneas es la salida de una máquina.

```text
$ sudo ./0-requisitos.sh / 8080; echo "salida: $?"
listo: no encontré faltas
salida: 0
$ sudo ./1-paquetes.sh; echo "salida: $?"
(recortado)
Not attempting to start NGINX, port 80 is already in use.
(recortado)
listo: nginx y curl instalados
salida: 0
$ sudo ./2-sitio.sh / 8080; echo "salida: $?"
(cambiado, cambiado, quitado)
salida: 0
$ sudo ./3-servicio.sh 8080; echo "salida: $?"
(recortado)
listo: 127.0.0.1:8080 entrega lista.txt
salida: 0
```

Después comparó las cinco fotos de las dos máquinas: `<` es la primera y `>`, la segunda. Está recortado: los paréntesis dicen qué líneas se resumen, y puede faltar alguna que no tenga efecto.

```text
$ diff -r primera segunda
paquetes.txt
< ii  strace (versión)
  (y otros programas instalados en clases anteriores)
> ii  apache2 (versión)
  (y otros paquetes que apache2 trae consigo)
arranque.txt
> apache2.service
puertos.txt
> *:80
etc-contenido.txt
  con otro hash en cada una: /etc/hostname, /etc/hosts, /etc/machine-id,
  /etc/fstab, /etc/passwd, /etc/group, /etc/shadow
  (y otros de las cuentas)
> (hash)  /etc/apache2/apache2.conf
  (y otros de /etc/apache2)
permisos.txt
< lrwxrwxrwx root root (…)/multi-user.target.wants/nginx.service /usr/lib/systemd/system/nginx.service
> lrwxrwxrwx root root (…)/multi-user.target.wants/nginx.service /lib/systemd/system/nginx.service
< drwxr-x--x marta ferreteria /srv/ferreteria
> drwxr-x--x root root /srv/ferreteria
< drwxr-xr-x marta ferreteria /srv/ferreteria/precios
> drwxr-xr-x root root /srv/ferreteria/precios
< -rw------- marta ferreteria /srv/ferreteria/sueldos.txt
  (y stock.txt y pedidos, de la clase 9, también solo en la primera)
< -rw-r--r-- marta ferreteria /srv/ferreteria/precios/lista.txt
> -rw-r--r-- root root /srv/ferreteria/precios/lista.txt
  (y otros de /etc/apache2)
```

apache2 es otro servidor web. Al instalar la segunda máquina, el sobrino dejó marcada la opción «servidor web». `*:80` quiere decir el puerto 80 en todas las direcciones. En las líneas que empiezan con `l`, un enlace, lo último es adónde lleva.

1. Poné cada diferencia en uno de los tres grupos de la lectura 3 y justificá la que más dudaste.
2. El informe del sobrino dice: «Los cuatro scripts salieron con 0, así que la segunda quedó igual que la primera». Escribí qué sostiene esta evidencia y qué no.
3. ¿Qué línea de las salidas ya avisaba del puerto 80, y por qué el 1 salió con 0 igual?
4. `/etc/nginx/sites-available/ferreteria` no figura en la comparación. ¿Qué te dice eso?
5. ¿Podés saber si las dos publican los mismos precios? Si no, ¿qué comando agregarías?
6. Decidí qué cambiarías en la hoja, en los scripts y en la segunda máquina, y en qué orden.

**Para retomar:** guardá las seis respuestas.

## 5. El horario de Iván (25 min)

**Sin ayuda.** Caso ficticio. Iván tiene un script que publica los horarios del consultorio de Nora. En la máquina `recepcion` anduvo todo el año:

```bash
#!/bin/bash
# publicar.sh: pone el horario de hoy en la carpeta que publica nginx.
# Uso: publicar.sh RAIZ
raiz="${1%/}"
origen="/home/ivan/horarios/$(hostname).txt"
destino="$raiz/srv/turnos/publico/horarios.txt"
mkdir -p "$raiz/srv/turnos/publico"
cp "$origen" "$destino"
chmod 644 "$destino"
echo "listo: horarios publicados"
```

`hostname` escribe el nombre del equipo. Iván montó otra máquina, `recepcion-2`, con el mismo sitio en el 8082, y copió su carpeta `/home/ivan/horarios` entera. Este es su registro del lunes 2 de marzo:

```text
$ sudo ./publicar.sh /; echo "salida: $?"
cp: cannot stat '/home/ivan/horarios/recepcion-2.txt': No such file or directory
listo: horarios publicados
salida: 0
$ curl -i http://127.0.0.1:8082/horarios.txt
HTTP/1.1 200 OK
(recortado)
```

Y sus tres frases: «El `cp` protestó porque el archivo ya estaba. Salió con 0 y la página da 200, así que los horarios de marzo están publicados. Igual, para que no moleste, le voy a poner `recepcion` de nombre a la máquina nueva».

Entregá, primero en papel:

- qué paso falló, cuál es la causa y por qué el script salió con 0;
- qué ve alguien que abre la página, y qué te dice el 200 sobre lo que había en esa carpeta **antes** del lunes;
- un dictamen de cada una de las tres frases;
- el script corregido, y qué comprobación mostraría que publicó lo de marzo;
- la prueba más corta que habría encontrado el problema en la primera máquina, sin montar otra.

Si tenés terminal, corré tus pruebas con `/tmp/otra`, sin `sudo`. Nunca lo llames sin argumentos ni con `/`: leyéndolo, explicá por qué.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## En la segunda máquina virtual (aparte, unos 90 minutos)

**Esta parte no se corrió en Debian 13 con apt, nginx y systemd.** Si tu salida es otra, vale la tuya: anotala. Acá, y solo acá, van `sudo` y `/`.

**Cuánto pide.** La guía de instalación de Debian recomienda, sin escritorio, 1 GB de memoria (512 MB como mínimo) y 4 GB de disco. La memoria se ocupa solo mientras la máquina corre. El disco, si lo dejás «dinámicamente asignado», empieza chico y crece con el uso hasta ese tope. Las snapshots y la imagen de instalación ocupan aparte. Mirá primero cuánto tenés libre, como en la clase 3.

**Si no alcanza:**

- **Falta memoria:** apagá la primera máquina. No hace falta que corran las dos a la vez; sus fotos ya están guardadas.
- **Falta disco:** no borres la primera máquina ni sus snapshots para hacer lugar. Quedate con la carpeta y los registros del tramo 4: la práctica está completa sin esto.

1. **Instalá Debian** como en la clase 3, sin escritorio, con otro nombre, por ejemplo `ferreteria-2`. Dejá sin marcar «servidor web». Si dejás vacía la contraseña de root, la guía dice que tu cuenta queda con permiso para usar `sudo`; si no, trabajá con `su -`, como en la clase 13, y con rutas completas. No la clones de la primera. Dejá la red como viene (NAT) y no configures un reenvío de puertos.
2. **Pasá los cuatro scripts, la hoja y la lista** a la máquina nueva. Las clases anteriores no enseñan un método. Si ya tenés uno para pasar archivos, usalo. Si no, escribilos con `nano`: los de referencia suman unas 160 líneas, así que calculá tiempo aparte. Compará el número de `cksum` de cada uno con el de tu copia: si difiere, hay un error de tipeo. Anotá cómo llegaron: también es un paso.
3. **Apagala y sacá una snapshot**, «recién instalada». Encendela y sacá la foto `0-nueva` con los cinco comandos de la clase 13.
4. **Seguí tu hoja, sin salirte.** Un script por vez, cada uno con `; echo "salida: $?"`. Anotá antes qué esperás.
5. **Cuando algo falle**, y es probable: anotá el código, el mensaje y la causa; corregí el script o la hoja **afuera** de esta máquina; volvé a la snapshot y empezá de cero. Al volver se pierde lo hecho después: por eso las correcciones van afuera.
6. **Cuando una corrida entera salga sin arreglos a mano**, pedí la lista con `curl -s http://127.0.0.1:8080/lista.txt | cmp - RUTA-DE-TU-COPIA`; `cmp` no escribe nada si son iguales. Reiniciá con `sudo reboot`, comprobá `systemctl is-active nginx` y repetí el pedido.
7. **Sacá la foto `1-final`** y comparala con la última de la primera máquina. Clasificá las diferencias como en el tramo 4.

**Si algo falla acá:**

- **`sudo` dice `command not found` y el archivo está:** le falta la `x`; `chmod u+x`.
- **El 1:** sin red, mirá que en la configuración de la máquina virtual el cable esté conectado. No sigas con el 2 hasta que salga con 0.
- **El 2:** leé qué ruta nombra. Si dice «No cambié nada», falta un requisito.
- **El 3:** si falla `nginx -t`, corregí lo que indica. Si falla `curl`, mirá el log (archivo de registro) de errores de nginx, donde anota lo que no pudo hacer, con `sudo tail /var/log/nginx/error.log`, y `sudo ss -ltnp`.
- **Para volver atrás:** la snapshot. En esta máquina no hay nada que cuidar, si las correcciones ya están afuera.

Entre el 1 y el 3, nginx escucha en el puerto 80 de todas las direcciones: no cortes ahí. Al terminar, `ss -ltn` no tiene que mostrar el 80.

> **Fuente:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), tiene licencia CC BY-NC-SA 4.0: solo se enlaza. Cuánta memoria y disco pide Debian, de [§3.4](https://www.debian.org/releases/trixie/amd64/ch03s04.es.html), y qué instala «servidor web» y qué pasa con `sudo`, de [§6.3](https://www.debian.org/releases/trixie/amd64/ch06s03.es.html) de su guía de instalación; la memoria y el disco dinámico, de [Creating a New Virtual Machine](https://www.virtualbox.org/manual/topics/create-vm.html) y [Virtual Storage](https://www.virtualbox.org/manual/topics/storage.html), del manual de VirtualBox; el aviso del puerto 80, de [nginx.postinst](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx.postinst/), del paquete de Debian. Todo eso solo se enlaza. Los casos, los scripts, el imitador y los registros son propios. El mensaje de `cp` es de una prueba propia en una carpeta, con otro nombre de equipo.
