# Tres scripts y su hoja de orden

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de la clase, `man bash`, `man ln`, `man systemctl` y tu registro de la clase 13. Sirve para buscar cómo se escribe algo, no para que te den el script hecho. En el tramo 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no.

**Dónde trabajar.** Anotá cuál elegiste:

- **Ensayo:** cualquier terminal con Bash, en Linux, en macOS o en Windows con [WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Instalar WSL pide permisos de administrador; si no los tenés, usá la vía en papel. No hace falta máquina virtual, ni nginx, ni `sudo`. Con esto se hacen los cinco tramos, salvo la parte «En el servidor» del 4.
- **Ensayo y servidor:** lo mismo, adentro de la máquina virtual de la clase 13. En la parte «En el servidor» del tramo 4 corrés los tres scripts de verdad; suma unos 25 minutos.
- **En papel:** si no tenés terminal, escribís a mano los scripts, las predicciones y la hoja de orden. Donde dice «corré», dejá la predicción y comparala con las salidas de la solución. Anotá «predicho», no «ejecutado».

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje. En el ensayo siempre podés empezar de nuevo: borrás la carpeta y la volvés a crear.

**La regla del ensayo.** Todo lo que está fuera de la parte «En el servidor» se corre **sin `sudo` y con `/tmp/ensayo`, nunca con `/`**, y `3-servicio.sh`, siempre con los dobles del tramo 3. También si trabajás adentro de la máquina virtual.

## 1. Qué cambia y qué no (20 min)

1. **Antes de abrir nada**, escribí de memoria qué valen `$1`, `$2` y `$#` si alguien corre `./sitio.sh /tmp/ensayo 8080`, y si corre `./sitio.sh "" 8080`.
2. En [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester, leé el principio de «Shell Scripting», hasta la lista de variables especiales. Buscá la función `mcd`. ¿Cómo recibe el nombre de la carpeta? ¿Por qué va entre comillas dobles? ¿Qué pasa si se la llama dos veces con el mismo nombre?
3. Volvé a la entrada 3 de tu registro de la clase 13, o a su versión en la lectura 1. Clasificá cada dato en parámetro, valor fijo, requisito o decisión de una persona: el puerto, la dirección `127.0.0.1`, la carpeta `precios`, `lista.txt`, el nombre `ferreteria`, los permisos del archivo, que nginx esté instalado y que `default` se desactive. Justificá los dos que más dudaste.

**Para retomar:** guardá la clasificación.

## 2. El script del sitio, ensayado (65 min)

**La carpeta de ensayo.** Escribí estos comandos en un archivo aparte, `preparar.txt`, porque los vas a repetir:

```sh
mkdir -p ~/montaje
mkdir -p /tmp/ensayo/srv/ferreteria/precios
mkdir -p /tmp/ensayo/etc/nginx/sites-available /tmp/ensayo/etc/nginx/sites-enabled
echo "martillo 9800" > /tmp/ensayo/srv/ferreteria/precios/lista.txt
echo "sitio de ejemplo" > /tmp/ensayo/etc/nginx/sites-available/default
ln -s /tmp/ensayo/etc/nginx/sites-available/default /tmp/ensayo/etc/nginx/sites-enabled/default
```

Para empezar de cero: `rm -r /tmp/ensayo`, con la ruta escrita entera, y otra vez los comandos. `/tmp` se puede vaciar al reiniciar la máquina: ahí va solo el ensayo. Los scripts se guardan en `~/montaje`.

1. **Escribí `~/montaje/2-sitio.sh`.** Podés partir de los fragmentos de las lecturas; el resto lo completás vos. Tiene que cumplir esto:
   - recibe `RAIZ` y `PUERTO`; si faltan, si sobran o si `RAIZ` no empieza con `/`, muestra el uso en la salida de errores y sale con 2;
   - si el puerto no es un número de 1 a 65535, también sale con 2. Pista: `[ "$puerto" -ge 1 ]` da falso, con un mensaje, si `puerto` es una palabra, pero acepta `" 8080"` y `"+8080"`. `[[ "$puerto" == *[!0-9]* ]]` se cumple si hay algo que no sea una cifra;
   - **antes de cambiar nada**, comprueba que existan `srv/ferreteria/precios`, `etc/nginx/sites-available` y `etc/nginx/sites-enabled` bajo la raíz y que en el lugar del enlace no haya otra cosa. También, que el archivo del sitio, si ya está, sea un archivo común y no un enlace, porque escribir en un enlace cambia el archivo al que lleva; y que `default`, si está en `sites-enabled`, sea un enlace, porque un archivo común puede tener algo que no está en otro lado. Si algo no está bien, dice qué es y sale con 1;
   - deja el archivo del sitio con sus cuatro líneas y permisos 644, el enlace que lo activa y el enlace `default` borrado;
   - en cada paso dice si cambió algo o si estaba igual, y corta con 1 si un cambio falla;
   - no llama a `nginx` ni a `systemctl`.

   Dale `chmod u+x` y controlá la sintaxis sin correrlo: `bash -n ~/montaje/2-sitio.sh`.
2. **La tabla, antes de probar.** Una fila por caso y tres columnas: qué dice, con qué código sale y qué cambia en `/tmp/ensayo`. Los casos van en este orden, uno atrás del otro:

   | Caso | Comando o preparación |
   | --- | --- |
   | a | `./2-sitio.sh /tmp/ensayo 8080`, con el ensayo recién creado |
   | b | El mismo, otra vez |
   | c | `./2-sitio.sh /tmp/ensayo 9090` |
   | d | `./2-sitio.sh /tmp/ensayo` |
   | e | `./2-sitio.sh "$noexiste" 8080`, con una variable que no definiste |
   | f | `./2-sitio.sh ensayo 8080`, parado en `/tmp` y llamando al script con su ruta completa |
   | g | `./2-sitio.sh /tmp/ensayo ocho`, y después `./2-sitio.sh /tmp/ensayo " 8080"`, con un espacio |
   | h | `./2-sitio.sh /tmp/nada 8080` |
   | i | Antes, `chmod 666` al archivo del sitio. Después, `./2-sitio.sh /tmp/ensayo 9090` |
   | j | Antes, borrá el enlace `ferreteria` y poné en su lugar un archivo común con ese nombre. Después, `./2-sitio.sh /tmp/ensayo 8080` |
   | k | Antes, borrá el archivo que pusiste en `j` y el archivo del sitio. En el lugar del segundo, creá un enlace a la lista: `ln -s /tmp/ensayo/srv/ferreteria/precios/lista.txt /tmp/ensayo/etc/nginx/sites-available/ferreteria`. Después, `./2-sitio.sh /tmp/ensayo 8080` |
   | l | Antes, borrá ese enlace y creá un archivo común, `/tmp/ensayo/etc/nginx/sites-enabled/default`. Después, `./2-sitio.sh /tmp/ensayo 8080` |

   Si tu versión no pasa el caso `e` leyéndola, **no lo corras** hasta corregirla.
3. **Comprobá cada fila**, con `echo $?` después de cada una. Sacá una foto **después de `a`** y otra **después de `b`**, y comparalas, para no depender de lo que dice el script. La primera:

   ```sh
   cd /tmp/ensayo
   { find etc srv -type f -exec cksum {} + ; ls -lR etc srv ; } > /tmp/foto-a.txt
   ```

   La segunda, igual, a `/tmp/foto-b.txt`. Después, `diff /tmp/foto-a.txt /tmp/foto-b.txt`. `cksum` da un número calculado con el contenido, como el hash SHA-256 de la clase 13, y `ls -lR` muestra permisos, enlaces y la hora de cada cambio, hasta el minuto. Si lo único distinto es una hora, el script volvió a escribir lo mismo: el estado que se pidió es igual. Si dan iguales, coincide lo que la foto mira; no prueba que no se haya reescrito nada.
4. En el caso `i`, compará lo que dice el script con lo que hizo. ¿Le avisa a quien lo corre? Decidí si lo cambiarías y cómo.

**Para retomar:** guardá el script, la tabla con predicciones y resultados y las dos fotos. Después del caso `l`, borrá `/tmp/ensayo` y volvé a crearlo.

## 3. El script del servicio, con dobles (35 min)

`3-servicio.sh` llama a `nginx`, `systemctl` y `curl`. Para probar **su lógica** sin un servidor se usan **dobles**: programas con el mismo nombre que no hacen nada, salvo escribir cómo los llamaron y salir con el código que elijas. Con dobles no hace falta `sudo` y no se toca ningún servicio. Este sirve para los tres:

```bash
#!/bin/bash
# Doble: escribe con qué nombre y argumentos lo llamaron, y no hace nada más.
# Sale con 1 si su nombre es el que está en FALLA; si no, con 0.
echo "[$(basename "$0") $*]"
[ "$(basename "$0")" != "$FALLA" ]
```

1. Creá la carpeta `/tmp/dobles` y guardá ahí tres copias, llamadas `nginx`, `systemctl` y `curl`, con `chmod u+x`. Bash busca un programa en las carpetas de la variable `PATH`, en orden: si la tuya va primera, encuentra los dobles.
2. Escribí `~/montaje/3-servicio.sh`. Recibe solo `PUERTO`, lo comprueba igual que el 2 y corre, cortando si algo falla: `nginx -t`; `enable`, solo si no estaba habilitado; `reload-or-restart`, y este pedido:

   ```sh
   curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null "http://127.0.0.1:$puerto/lista.txt"
   ```

   `-f` hace que `curl` salga con un código distinto de 0 si la respuesta es un error, como un 403 o un 404. `--retry` y `--retry-connrefused` insisten unos segundos, porque nginx puede tardar en abrir el puerto nuevo. Si falla, el script lo dice y sale con 1; si no, escribe `listo` con la dirección.
3. **Antes de correr**, anotá qué líneas entre corchetes esperás en cada caso, en orden, y el código de salida: sin fallas, y con `FALLA` en `nginx`, en `systemctl` y en `curl`. Comprobalo así:

   ```sh
   cd ~/montaje
   FALLA=nginx PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
   ```

   Las dos asignaciones de adelante valen solo para ese comando.
4. Con `FALLA=nginx`, ¿llegó a llamar a `systemctl`? ¿Por qué importa? Escribí dos cosas que esta prueba **no** muestra sobre un nginx de verdad. En esta clase, `3-servicio.sh` tampoco se corrió con nginx y systemd en Debian 13.

**Para retomar:** guardá el script y las cuatro salidas.

## 4. El orden y el resultado esperado (35 min)

1. Escribí `~/montaje/1-paquetes.sh`: `apt-get update` y después `apt-get install -y --no-upgrade nginx curl`, cada uno con su corte. En [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html) buscá qué hacen `-y` y `--no-upgrade`. ¿Qué podría cambiar en la segunda corrida, un mes después, sin `--no-upgrade`? Controlalo con `bash -n`: este script no se ensaya, porque instala de verdad. Solo se corre en la parte «En el servidor». En esta clase no se corrió en Debian 13.
2. Escribí `~/montaje/ORDEN.md` con las seis respuestas de la lectura 3. En «Qué tiene que existir antes», revisá qué usan los scripts que ninguno crea. En «Qué se espera ver», copiá salidas que hayas observado y marcá las que todavía no.
3. **Probá la hoja, no tu memoria.** En `ORDEN.md`, escribí aparte cómo se ensaya y cómo se corre en el servidor. Borrá `/tmp/ensayo` y seguí solo la parte del ensayo: **sin `sudo` y con `/tmp/ensayo`, nunca con `/`**. Cada vez que necesites algo que no está escrito, agregalo. En papel: tapá los scripts y seguí la hoja línea por línea; anotá cada dato que tuviste que recordar.

**En el servidor**, si tenés la máquina virtual de la clase 13 (sumá unos 25 minutos aparte; podés dejarlo para una sesión siguiente). Acá, y solo acá, van `sudo` y `/`. **Esta parte no se corrió en Debian 13 con apt, nginx y systemd**: si tu salida es otra, anotala.

La máquina tiene que estar como la dejaste: nginx andando, habilitado y con el sitio en el 8080, o en el puerto que hayas usado. Opcional: con la máquina apagada, sacá antes una snapshot. Hace falta `sudo`; si tu cuenta no puede usarlo, abrí aparte una terminal de root con `su -`, entrá con `cd /home/<tu-cuenta>/montaje` y sacá el `sudo` de adelante. Ahí `~` es `/root`: escribí las rutas completas.

4. **Sobre lo que ya está hecho.** Sacá una foto con los cinco comandos de la clase 13, en `~/registro/5-antes`. Anotá qué esperás que diga cada script. Después, desde `~/montaje`: `sudo ./1-paquetes.sh`, `sudo ./2-sitio.sh / 8080` y `sudo ./3-servicio.sh 8080`. Sacá la foto `6-despues` y compará con `diff -r`. ¿Qué probaría cada diferencia?
5. **Rehacerlo.** Deshacé la entrada 3 a mano, como dice tu registro: borrá el enlace `ferreteria`, volvé a crear el de `default` con `sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default`, corré `sudo nginx -t` y `sudo systemctl reload nginx`, y borrá `/etc/nginx/sites-available/ferreteria`. Hasta que corras el 2 y el 3, el puerto 80 vuelve a quedar abierto en la máquina virtual, como en la clase 13: no configures un reenvío de puertos y no cortes acá. Comprobá que el 8080 ya no conteste. Corré el 2 y el 3, sacá la foto `7-rehecho` y comparala con `5-antes`.

**Si algo falla en el servidor:**

- **El 1:** resolvé el error de apt antes de seguir.
- **El 2:** leé qué paso nombra. Si dice «No cambié nada», corregí eso; si no, corregí la causa y corrélo de nuevo.
- **El 3:** si `nginx -t` da error, no reinicies la máquina: nginx sigue con lo que tenía cargado. Corregí lo que indica y volvé a correr desde el script que falló. Si `curl` no recibe la lista, mirá `sudo tail /var/log/nginx/error.log` y `sudo ss -ltnp`, que muestra qué programa tiene cada puerto. Si el servicio no arranca, `sudo journalctl -u nginx`.
- **Para volver atrás:** deshacé la entrada 3 como en el punto 5 y rehacela a mano con tu registro. Si no podés, restaurá la snapshot, con los scripts y el registro ya copiados afuera.

**Para retomar:** guardá los tres scripts y `ORDEN.md`, con una copia fuera de la máquina virtual.

## 5. El script de Iván (25 min)

**Sin ayuda.** Caso ficticio. Iván escribió un script para publicar los horarios del consultorio de Nora:

```bash
#!/bin/bash
# turnos.sh: deja listo el sitio de turnos. Se puede correr las veces que haga falta.
# Uso: turnos.sh RAIZ PUERTO
raiz="${1%/}"
puerto="$2"
sitio="$raiz/etc/nginx/sites-available/turnos"
mkdir -p "$raiz/srv/turnos/publico"
if ! grep -qs "listen 127.0.0.1:$puerto;" "$sitio"; then
  echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/turnos/publico;
}" >> "$sitio"
fi
ln -sf "$sitio" "$raiz/etc/nginx/sites-enabled/turnos"
echo "listo: turnos en 127.0.0.1:$puerto"
```

`grep -qs` no escribe nada: sale con 0 si encuentra el texto. Iván manda esta prueba, hecha en una carpeta de ensayo, y dos frases: «Lo corrí dos veces y las fotos dan iguales. El plan ahora es usar el 8082 en lugar del 8081: lo corro con 8082 y queda».

```text
$ ./turnos.sh /tmp/ensayo 8081; echo $?
listo: turnos en 127.0.0.1:8081
0
$ ./turnos.sh /tmp/ensayo 8081; echo $?
listo: turnos en 127.0.0.1:8081
0
$ diff /tmp/foto-1.txt /tmp/foto-2.txt; echo $?
0
```

Entregá, primero en papel:

- un dictamen: qué demuestra la prueba de Iván y qué no;
- qué va a quedar en el archivo cuando lo corra con 8082, y qué consecuencia tendría en el servidor;
- otros dos problemas del script y qué está bien hecho;
- la prueba más corta que habría mostrado cada problema, y qué esperás de cada una;
- el script corregido.

Si tenés terminal, corré tus pruebas en `/tmp/ensayo`, sin `sudo`. Nunca lo llames sin argumentos: leyéndolo, explicá por qué.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), tiene licencia CC BY-NC-SA 4.0: solo se enlaza. `-f` y las opciones `--retry`, de [curl(1)](https://manpages.debian.org/trixie/curl/curl.1.en.html), que solo se enlaza. Los casos, los scripts, los dobles y las consignas son propios. La salida de Iván es de una prueba propia, con Bash 5.2.37 y 3.2.57, en una carpeta de ensayo.
