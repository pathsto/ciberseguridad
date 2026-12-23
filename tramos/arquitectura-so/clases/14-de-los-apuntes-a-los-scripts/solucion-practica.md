# Una resolución de referencia

**Qué se ejecutó y qué no.** `2-sitio.sh`, los dobles y `turnos.sh` se corrieron en una carpeta de ensayo, sin `sudo`, con Bash 5.2.37 y GNU coreutils 9.5, y de nuevo con el Bash 3.2.57 y las herramientas de macOS: dan los mismos códigos y cambian algunos mensajes. En las salidas, la ruta de esa carpeta figura como `/tmp/ensayo`. `3-servicio.sh` se corrió con dobles, y también con el `curl` real contra un puerto cerrado. **No se corrió nada con apt, nginx ni systemd, ni en una máquina virtual con Debian 13**: lo que se dice del servidor es una deducción. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Qué cambia y qué no

Con `/tmp/ensayo 8080`, `$1` es `/tmp/ensayo`, `$2` es `8080` y `$#` es 2. Con `"" 8080`, `$1` está vacío y `$#` **también es 2**: un argumento vacío cuenta. Contar argumentos no alcanza para saber si sirven.

`mcd` recibe la carpeta en `$1`, igual que un script. Las comillas evitan que un nombre con espacios se parta en dos. Usa `mkdir -p`, así que la segunda vez no da error y entra en la carpeta que ya estaba.

| Dato | Qué es | Por qué |
| --- | --- | --- |
| El puerto | Parámetro | Ya cambió una vez y puede estar ocupado |
| `127.0.0.1` | Decisión, escrita como valor fijo | Cambiarla abriría el servidor a otras máquinas: no conviene que sea un argumento más |
| La carpeta `precios` y el nombre `ferreteria` | Valor fijo | Es el sitio de este script |
| `lista.txt` | Requisito | Es un dato de Marta: el script no la inventa |
| Permisos 644 | Valor fijo | No dependen de quién lo corra |
| nginx instalado | Requisito del 2, resultado del 1 | Por eso hay un orden |
| Desactivar `default` | Decisión, hecha por el script | Se explica en la hoja |

También se puede defender que la carpeta publicada sea un parámetro, si el script fuera a servir para varios sitios. Hoy hay uno.

## 2. El script del sitio

```bash
#!/bin/bash
# 2-sitio.sh: deja escrito y activado el sitio de la ferretería.
# No carga nada en nginx: de eso se ocupa 3-servicio.sh.
# Uso: 2-sitio.sh RAIZ PUERTO
#   RAIZ    / en el servidor, o la ruta completa de una carpeta de ensayo
#   PUERTO  el de 127.0.0.1 donde va a contestar
# Sale con 0 si quedó como se pidió, 1 si algo falta o falla, 2 si se lo llamó mal.

if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
if [ -z "$puerto" ] || [[ "$puerto" == *[!0-9]* ]] ||
  ! [ "$puerto" -ge 1 ] || ! [ "$puerto" -le 65535 ]; then
  echo "$0: el puerto va de 1 a 65535" >&2
  exit 2
fi

sitio="$raiz/etc/nginx/sites-available/ferreteria"
enlace="$raiz/etc/nginx/sites-enabled/ferreteria"
ejemplo="$raiz/etc/nginx/sites-enabled/default"

# Primero mira todo. Si algo no está como espera, sale sin haber cambiado nada.
for carpeta in "$raiz/srv/ferreteria/precios" \
  "$raiz/etc/nginx/sites-available" "$raiz/etc/nginx/sites-enabled"; do
  if [ ! -d "$carpeta" ]; then
    echo "$0: falta $carpeta, o no la puedo ver. No cambié nada." >&2
    exit 1
  fi
done
if [ -e "$enlace" ] || [ -L "$enlace" ]; then
  if [ "$(readlink "$enlace")" != "$sitio" ]; then
    echo "$0: $enlace ya existe y no lleva a $sitio. No cambié nada." >&2
    exit 1
  fi
fi
if [ -L "$sitio" ] || { [ -e "$sitio" ] && [ ! -f "$sitio" ]; }; then
  echo "$0: $sitio no es un archivo común. No cambié nada." >&2
  exit 1
fi
if [ -e "$ejemplo" ] && [ ! -L "$ejemplo" ]; then
  echo "$0: $ejemplo no es un enlace. No cambié nada." >&2
  exit 1
fi

# El archivo del sitio
contenido="server {
    listen 127.0.0.1:$puerto;
    root /srv/ferreteria/precios;
}"
if [ -f "$sitio" ] && [ "$(cat "$sitio")" = "$contenido" ]; then
  echo "igual:    $sitio"
else
  if [ -f "$sitio" ]; then
    echo "antes decía:"
    cat "$sitio"
  fi
  echo "$contenido" > "$sitio" || exit 1
  echo "cambiado: $sitio"
fi
chmod 644 "$sitio" || exit 1

# El enlace que lo activa
if [ -L "$enlace" ]; then
  echo "igual:    $enlace"
else
  ln -s "$sitio" "$enlace" || exit 1
  echo "cambiado: $enlace"
fi

# El sitio de ejemplo, desactivado
if [ -L "$ejemplo" ]; then
  rm "$ejemplo" || exit 1
  echo "quitado:  $ejemplo"
else
  echo "igual:    no hay un enlace $ejemplo"
fi
```

La barra al final de una línea hace que siga en la de abajo. Hay otras formas válidas: escribir siempre con `>` sin comparar también es idempotente, aunque no puede decir si cambió algo.

| Caso | Qué dice | Código | Qué cambia |
| --- | --- | --- | --- |
| a | `cambiado`, `cambiado`, `quitado` | 0 | El archivo, el enlace y `default` |
| b | `igual` tres veces | 0 | Nada, según el script; las fotos coinciden en contenido, permisos y enlaces |
| c | `antes decía` con el 8080, `cambiado`, `igual`, `igual` | 0 | Solo el archivo: tiene 9090 y nada del 8080 |
| d, e, f | El uso | 2 | Nada |
| g | Las dos veces, «el puerto va de 1 a 65535»; según cómo lo compruebes, antes puede aparecer un aviso de `[` | 2 | Nada |
| h | `falta /tmp/nada/srv/ferreteria/precios…` | 1 | Nada |
| i | `igual` tres veces | 0 | Los permisos: de 666 a 644 |
| j | `ya existe y no lleva a…` | 1 | Nada: el archivo sigue en 9090 |
| k | `…sites-available/ferreteria no es un archivo común. No cambié nada.` | 1 | Nada: la lista de precios sigue diciendo lo mismo |
| l | `…sites-enabled/default no es un enlace. No cambié nada.` | 1 | Nada |

Las salidas de `a`, `b` y `c`:

```text
$ ./2-sitio.sh /tmp/ensayo 8080
cambiado: /tmp/ensayo/etc/nginx/sites-available/ferreteria
cambiado: /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
quitado:  /tmp/ensayo/etc/nginx/sites-enabled/default
$ ./2-sitio.sh /tmp/ensayo 8080
igual:    /tmp/ensayo/etc/nginx/sites-available/ferreteria
igual:    /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
igual:    no hay un enlace /tmp/ensayo/etc/nginx/sites-enabled/default
$ ./2-sitio.sh /tmp/ensayo 9090
antes decía:
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
cambiado: /tmp/ensayo/etc/nginx/sites-available/ferreteria
igual:    /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
igual:    no hay un enlace /tmp/ensayo/etc/nginx/sites-enabled/default
```

- **El caso `e`** es el peligroso. Sin la comprobación de `/`, la raíz queda vacía y el script apunta al `/etc` real. En el ensayo, sin `sudo`, lo frenarían los requisitos o los permisos; en el servidor, con `sudo`, no lo frenaría nada.
- **El caso `g`** con el espacio pasa si solo se compara con `-ge` y `-le`: el archivo queda con `listen 127.0.0.1: 8080;`. Con las mismas líneas se frenan `"+8080"`, `"8080 "`, un texto vacío y 70000.
- **El caso `j`** muestra para qué sirve comprobar primero. Si la revisión del enlace estuviera después de escribir el archivo, el script saldría con 1 y el puerto ya sería otro.
- **El caso `k`** pisa la lista de precios si no se comprueba: `>` sigue el enlace y escribe la configuración adentro de `lista.txt`, con código 0. Lo que decía queda solo en la pantalla.
- **El caso `l`** no pierde nada, pero engaña: sin la comprobación, el script dice «no hay un enlace» y sale con 0, y el archivo `default` sigue activado.
- **El caso `i`** deja el estado bien y el informe incompleto: «igual» habla del contenido, y nadie se entera de que los permisos estaban abiertos. Una mejora: antes del `chmod`, `[ -n "$(find "$sitio" -perm 644)" ] || echo "permisos: los dejo en 644"`. `-n` pregunta si el texto no está vacío. También es defendible dejarlo como está, si la hoja lo aclara.

## 3. El script del servicio

```bash
#!/bin/bash
# 3-servicio.sh: carga lo que está escrito, deja nginx habilitado y lo comprueba.
# Uso: 3-servicio.sh PUERTO     (el mismo PUERTO que en 2-sitio.sh)
# Sale con 0 si el servidor entrega la lista, 1 si algo falla, 2 si se lo llamó mal.

if [ "$#" -ne 1 ]; then
  echo "Uso: $0 PUERTO" >&2
  exit 2
fi
puerto="$1"
if [ -z "$puerto" ] || [[ "$puerto" == *[!0-9]* ]] ||
  ! [ "$puerto" -ge 1 ] || ! [ "$puerto" -le 65535 ]; then
  echo "$0: el puerto va de 1 a 65535" >&2
  exit 2
fi

nginx -t || exit 1
systemctl is-enabled --quiet nginx || systemctl enable nginx || exit 1
systemctl reload-or-restart nginx || exit 1

if ! curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null \
  "http://127.0.0.1:$puerto/lista.txt"; then
  echo "$0: 127.0.0.1:$puerto no entrega lista.txt" >&2
  exit 1
fi
echo "listo: 127.0.0.1:$puerto entrega lista.txt"
```

El puerto se comprueba también acá. Con un texto vacío, `curl` pediría a `http://127.0.0.1:/lista.txt`, que es el puerto 80: no el que se quería comprobar.

Con los dobles:

```text
$ FALLA= PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl reload-or-restart nginx]
[curl -fsS --retry 5 --retry-delay 1 --retry-connrefused -o /dev/null http://127.0.0.1:8080/lista.txt]
listo: 127.0.0.1:8080 entrega lista.txt
salida: 0
$ FALLA=nginx PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
salida: 1
$ FALLA=systemctl PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl enable nginx]
salida: 1
```

Con `FALLA=curl` aparecen las mismas cuatro líneas que sin fallas, después `./3-servicio.sh: 127.0.0.1:8080 no entrega lista.txt`, y sale con 1.

- **Con `FALLA=nginx` no llama a `systemctl`.** Importa porque, si nginx estuviera parado, `reload-or-restart` intentaría arrancarlo con un archivo roto.
- **Con `FALLA=systemctl`**, el doble falla en todas sus llamadas: `is-enabled` da falso, entonces prueba `enable`, que también falla. Que aparezcan las dos es lo correcto.
- **Lo que no muestra:** que nginx entienda el archivo, que `www-data` pueda leer la lista o que el puerto esté libre. El «listo» de esta prueba es del doble de `curl`, que nunca pidió nada.

Con el `curl` real y un puerto cerrado, insistió durante cinco segundos y el script salió con 1. No se observó una respuesta 200, y el script no se corrió con nginx y systemd en Debian 13.

## 4. El orden y el resultado esperado

Este no se corrió en Debian 13: solo se controló su sintaxis, con `bash -n`.

```bash
#!/bin/bash
# 1-paquetes.sh: instala nginx y curl si faltan. Necesita root y conexión.
# Uso: 1-paquetes.sh
apt-get update || exit 1
apt-get install -y --no-upgrade nginx curl || exit 1
echo "listo: nginx y curl instalados"
```

`-y` contesta que sí a las preguntas, porque un script no puede contestar. Sin `--no-upgrade`, `apt-get install` actualiza nginx si hay una versión nueva: la segunda corrida cambiaría algo que nadie pidió. Las actualizaciones hacen falta, pero son otra tarea, con su propia entrada en el registro. Aun así, este script depende de lo que ofrezcan los repositorios ese día: en una máquina nueva puede instalar otra versión.

`apt-get update` puede salir con 0 aunque una descarga haya fallado por un problema pasajero; con `--error-on=any` también corta ahí.

**`ORDEN.md`:**

```text
# Servidor de precios de la ferretería

Antes de empezar
- Debian 13, con red y una cuenta que pueda usar sudo.
- /srv/ferreteria/precios/lista.txt, y que www-data pueda pasar y leer
  (751 en ferreteria, 755 en precios, 644 en la lista). Los scripts no crean esto.
- Un puerto libre en 127.0.0.1. Acá se usa 8080.

Para ensayar, sin sudo y sin tocar el servidor
1. Crear /tmp/ensayo con preparar.txt, y los dobles en /tmp/dobles.
2. ./2-sitio.sh /tmp/ensayo 8080
3. FALLA= PATH="/tmp/dobles:$PATH" ./3-servicio.sh 8080
El 1 no se ensaya.

Orden en el servidor, desde la carpeta de los scripts
1. sudo ./1-paquetes.sh
2. sudo ./2-sitio.sh / 8080
3. sudo ./3-servicio.sh 8080       con el mismo puerto que el 2
Entre el 1 y el 3 no cortar: ver el puerto 80 en «Qué no hacen».

Qué se espera la primera vez
- Los tres salen con 0.                                     [falta comprobar]
- El 2 dice cambiado, cambiado, quitado.                     [visto en el ensayo]
- El 3 termina en «listo: 127.0.0.1:8080 entrega lista.txt».   [visto con dobles]
- curl -i http://127.0.0.1:8080/lista.txt da 200.            [falta comprobar]

Qué se espera la segunda vez
- Los tres salen con 0, y el 2 dice igual tres veces.        [el 2, visto en el ensayo]

Si uno falla
- Leer el mensaje, corregir la causa y volver a correr desde ese script.
- Si el 2 dice «antes decía», copiar ese texto al registro: no queda en otro lado.
- Si falla el 3 en nginx -t: no reiniciar la máquina hasta que salga con 0.
- Si falla el 3 en curl: error.log de nginx, y ss -ltnp para ver quién tiene el puerto.

Qué no hacen
- No crean la lista, ni cuentas, ni permisos en /srv.
- No cierran el puerto 80 hasta el final. Al terminar los tres, este sitio contesta
  solo en 127.0.0.1. Entre el 1 y el 3, o si se vuelve al sitio de ejemplo, nginx
  escucha en el puerto 80 de todas las direcciones: no configurar un reenvío de
  puertos, y no irse dejándolo así.
- No deshacen. Para volver atrás: borrar el enlace ferreteria, crear el de default,
  nginx -t, reload y borrar el archivo del sitio.
```

En lugar de «falta comprobar» va lo que hayas visto vos. Si al seguir la hoja tuviste que recordar el puerto, la carpeta o el `chmod u+x`, eso faltaba escribir.

**En el servidor (deducción, no ejecutado).** Sobre lo ya hecho, el 1 no instala nada, el 2 dice `igual` tres veces y el 3 termina en `listo`. La comparación entre `5-antes` y `6-despues` tendría que salir vacía. Si aparece una diferencia en el archivo del sitio, tu script y tu registro no decían lo mismo; en `arranque.txt`, nginx no estaba habilitado. El 3 no corre `enable` si no hace falta, y por eso no debería aparecer el cambio de `/lib` a `/usr/lib` que explica la solución de la clase 13.

Después de rehacerlo, el 2 dice `cambiado`, `cambiado`, `quitado`, y `7-rehecho` tendría que dar igual que `5-antes`: mismo contenido, mismo dueño, mismos permisos y mismos enlaces. Eso muestra que los scripts 2 y 3 reemplazan a la entrada 3 **en esta máquina**. No muestra que el 1 instale bien, porque los paquetes ya estaban, ni que alcance para otra.

## 5. El script de Iván

**Qué demuestra su prueba.** Que, con el mismo puerto y en esa carpeta, dos fotos coinciden en lo que miran. Leyendo el script se entiende por qué: la segunda vez encuentra la línea y no agrega. No muestra qué miran las fotos ni cuándo se sacaron, si el resultado es el pedido, ni qué pasa con otro puerto, que es lo que piensa hacer.

**Con 8082.** El script no pregunta «¿el archivo es como tiene que ser?», sino «¿aparece esta línea?». No aparece, y agrega otro bloque:

```text
$ ./turnos.sh /tmp/ensayo 8082; echo $?
listo: turnos en 127.0.0.1:8082
0
$ cat /tmp/ensayo/etc/nginx/sites-available/turnos
server {
    listen 127.0.0.1:8081;
    root /srv/turnos/publico;
}
server {
    listen 127.0.0.1:8082;
    root /srv/turnos/publico;
}
```

Después de recargar, nginx atendería en los dos puertos (deducción). El plan era reemplazar el 8081, y quedaría abierto sin que nadie lo sepa. La foto que lo muestra es la de los puertos.

**Otros problemas.** Alcanza con dos:

- **Dice «listo» aunque falle.** Ningún paso corta. Con `etc/nginx` borrado del ensayo:

  ```text
  $ ./turnos.sh /tmp/ensayo 8081; echo $?
  ./turnos.sh: line 12: /tmp/ensayo/etc/nginx/sites-available/turnos: No such file or directory
  ln: failed to create symbolic link '/tmp/ensayo/etc/nginx/sites-enabled/turnos': No such file or directory
  listo: turnos en 127.0.0.1:8081
  0
  ```

- **No comprueba los argumentos.** Sin ninguno, la raíz queda vacía y apunta al `/etc` y al `/srv` reales. Con `sudo`, crearía carpetas y dejaría un sitio con `listen 127.0.0.1:;`. Por eso no se prueba: se lee.
- **«Listo» promete de más.** Solo escribió archivos: nada se cargó. Tampoco avisa que falta `horarios.txt`.

También valen: `ln -sf` pisa lo que hubiera con ese nombre, no fija los permisos y no dice qué cambió.

**Qué está bien.** `mkdir -p` se puede repetir. `ln -sf` también, porque el enlace lleva a un archivo y siempre al mismo. Las variables van entre comillas.

**Las pruebas más cortas.** Para el primero, correrlo con 8081, con 8082 y mirar el archivo: se espera un solo bloque. Para el segundo, borrar `etc/nginx` del ensayo y correrlo: se espera un código distinto de 0 y ningún «listo».

**El arreglo.** El mínimo es escribir el archivo entero en lugar de agregar, cortar en cada paso y comprobar los argumentos:

```bash
#!/bin/bash
# turnos.sh: escribe y activa el sitio de turnos. No carga nada en nginx.
# Uso: turnos.sh RAIZ PUERTO
if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
puerto="$2"
if [ -z "$puerto" ] || [[ "$puerto" == *[!0-9]* ]] ||
  ! [ "$puerto" -ge 1 ] || ! [ "$puerto" -le 65535 ]; then
  echo "$0: el puerto va de 1 a 65535" >&2
  exit 2
fi
sitio="$raiz/etc/nginx/sites-available/turnos"
mkdir -p "$raiz/srv/turnos/publico" || exit 1
echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/turnos/publico;
}" > "$sitio" || exit 1
ln -sf "$sitio" "$raiz/etc/nginx/sites-enabled/turnos" || exit 1
echo "escrito: turnos en 127.0.0.1:$puerto; falta recargar nginx"
```

Corrido con 8081 y después con 8082, deja un solo bloque, el del 8082; sin `etc/nginx`, sale con 1 y no dice «escrito». Con el puerto vacío, `" 8080"`, `"+8080"` o 70000, sale con 2 y no toca nada. Este arreglo es el mínimo: no comprueba todo antes del primer cambio, como sí hace `2-sitio.sh`.

> **Fuente:** `-y`, `--no-upgrade` y `--error-on`, de [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); que en un script conviene `apt-get` y no `apt`, de «Script usage and differences from other APT tools» en [apt(8)](https://manpages.debian.org/trixie/apt/apt.8.en.html); `reload-or-restart`, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); `mcd`, de «Shell Scripting» en [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), CC BY-NC-SA 4.0. Todo eso solo se enlaza. Los scripts, las salidas y el razonamiento son propios.
