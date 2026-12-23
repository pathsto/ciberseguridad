# Una resolución de referencia

**Qué se ejecutó y qué no.** Los tramos 1, 2, 3 y 5 se corrieron en una carpeta temporal, sin `sudo`, con Bash 5.2.37 y GNU coreutils 9.5, y de nuevo con Bash 3.2.57 y las herramientas de macOS: dan los mismos códigos, y solo cambia el texto de algunos mensajes de `cp` y `chmod`. `nginx`, `systemctl` y `curl` son los del imitador. En las salidas, la carpeta figura como `/tmp/otra`. **No se corrió nada con apt, nginx ni systemd, ni se montó una segunda máquina virtual**: lo que se dice de ella es una deducción. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Qué dice un código

`$?` guarda el código del último comando, y cambia con cada uno que corre, también con un `echo`. The Missing Semester dice que un 0 «suele» querer decir que todo anduvo, y que el código sirve además para decidir si se corre otro comando, con `&&` y `||`. Los que corren sin mirar son los dos últimos, con `;`. `false || echo …` también sigue después de una falla, pero porque la miró.

| Caso | Mensaje | `salida:` | ¿Corrió alguna línea del script? |
| --- | --- | --- | --- |
| a | `falta /tmp/nada/srv/ferreteria/precios…` | 1 | Sí: miró y se detuvo |
| b | El uso | 2 | Sí, solo la comprobación de los argumentos |
| c | `./2-sito.sh: No such file or directory` | 127 | No |
| d | `./copia.sh: Permission denied` | 126 | No |
| e | El de `a`, y `sigue` | 0 | Sí |
| f | El de `a`, sin `sigue` | 1 | Sí |

**El que miente es el `e`:** ese 0 es de `echo "sigue"`. El 2 salió con 1 y nadie lo anotó. En el `f`, `echo` no corrió y `$?` siguió siendo el del 2.

**El 1 en lugar del 127.** Bash devolvió 127 al 3, que es quien había llamado a `nginx`. La línea dice `nginx -t || exit 1`, y el script salió con 1. El número se perdió; el mensaje conserva las tres cosas que hacen falta: qué script, qué línea y qué faltaba.

## 2. La otra máquina

| Caso | Quién corta y qué dice | Código | Causa | Dónde se corrige |
| --- | --- | --- | --- | --- |
| a | El 2: `falta …/srv/ferreteria/precios` | 1 | La carpeta venía de la clase 9 | En la hoja, con su comando |
| b | El 2: `falta …/etc/nginx/sites-available` | 1 | No se corrió el 1. Ya faltaba en `a`, y el mensaje no lo decía | En el orden de la hoja |
| c | El 3: `curl: (7) Failed to connect…` y `no entrega lista.txt` | 1 | Nadie escribió el sitio: el 3 cargó el de ejemplo | En el orden |
| d | El 2 sale con 0. El 3: `curl: (22) … 403` y `no entrega lista.txt` | 1 | `ferreteria` está en 700: www-data no pasa. Además, falta la lista | Permisos y lista, en la hoja y en el 0 |
| e | El 3, igual que en `d` | 1 | Los mismos permisos. La lista ya está | Ídem |
| f | Nadie: `listo` y `martillo 9800` | 0 | — | — |
| g | Nadie: `listo`. El pedido muestra `lunes 9 h` | 0 | Contesta `agenda`, el primero por orden alfabético | En el 0, y comparando el contenido al final |

La salida del 3 en el caso `d`:

```text
$ OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080; echo "salida: $?"
[nginx -t]
[systemctl is-enabled --quiet nginx]
[systemctl reload-or-restart nginx]
curl: (22) The requested URL returned error: 403
./3-servicio.sh: 127.0.0.1:8080 no entrega lista.txt
salida: 1
```

- **`d` y `e` dan lo mismo, y no son lo mismo.** En `d` hay dos faltas y el 403 solo muestra la primera del camino: para saber que la lista no está habría que poder pasar. Si hubieras corregido solo las carpetas, el 403 se habría convertido en un 404. Se distinguen mirando la ruta, con `ls -l` o `namei -l`, no volviendo a correr el 3.
- **`g` sale con 0.** Comprobó que el 8080 entregue algo que se llame `lista.txt`. No comprobó de qué sitio. Con nginx, `nginx -t` habría escrito el aviso `conflicting server name` y salido con 0 (deducción, de su código fuente); el imitador no lo hace.
- **La hoja de la clase 14** avisaba de la carpeta, la lista y los permisos, del orden y del puerto libre. No decía con qué comando dejar los tres primeros, ni cómo comprobar el último.

## 3. Corregir y empezar de cero

```bash
#!/bin/bash
# 0-requisitos.sh: mira lo que los otros tres necesitan y ninguno crea.
# No cambia nada. Uso: 0-requisitos.sh RAIZ PUERTO   (los mismos que en 2-sitio.sh)
# Sale con 0 si no encontró faltas, 1 si falta algo, 2 si se lo llamó mal.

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

datos="$raiz/srv/ferreteria/precios"
activos="$raiz/etc/nginx/sites-enabled"
faltas=0
falta() {
  echo "falta: $1" >&2
  faltas=1
}
# otros RUTA PERMISO: ¿la clase de las demás cuentas tiene ese permiso?
otros() {
  [ -n "$(find "$1" -prune -perm "-$2" 2>/dev/null)" ]
}

# Los datos de Marta, y que www-data llegue a leerlos
if [ ! -f "$datos/lista.txt" ]; then
  falta "$datos/lista.txt, o no la puedo ver"
else
  for carpeta in "$raiz/srv" "$raiz/srv/ferreteria" "$datos"; do
    otros "$carpeta" 001 || falta "la x para las demás cuentas en $carpeta"
  done
  otros "$datos/lista.txt" 004 || falta "la r para las demás cuentas en $datos/lista.txt"
fi

# Otro sitio activo con la misma dirección y el mismo puerto
for otro in "$activos"/*; do
  if [ -f "$otro" ] && [ "$otro" != "$activos/ferreteria" ] &&
    grep -Eq "127\.0\.0\.1:$puerto([^0-9]|\$)" "$otro"; then
    falta "un puerto sin usar: $otro ya nombra 127.0.0.1:$puerto"
  fi
done

if [ "$faltas" -ne 0 ]; then
  echo "$0: no cambié nada" >&2
  exit 1
fi
echo "listo: no encontré faltas"
```

Sobre `/tmp/otra` como quedó en `g`, y después con una falta por vez:

```text
$ ./0-requisitos.sh /tmp/otra 8080; echo "salida: $?"
falta: un puerto sin usar: /tmp/otra/etc/nginx/sites-enabled/agenda ya nombra 127.0.0.1:8080
./0-requisitos.sh: no cambié nada
salida: 1
```

| Cambio | Qué nombra | Código |
| --- | --- | --- |
| Sin el enlace `agenda` | `listo: no encontré faltas` | 0 |
| `precios` en 700 | `la x para las demás cuentas en …/precios` | 1 |
| La lista en 600 | `la r para las demás cuentas en …/lista.txt` | 1 |
| Sin la lista | `…/lista.txt, o no la puedo ver` | 1 |
| Puerto vacío, `" 8080"` | `el puerto va de 1 a 65535` | 2 |

Y con lo que había en el caso `e`, las tres faltas juntas:

```text
falta: la x para las demás cuentas en /tmp/otra/srv/ferreteria
falta: la x para las demás cuentas en /tmp/otra/srv/ferreteria/precios
falta: la r para las demás cuentas en /tmp/otra/srv/ferreteria/precios/lista.txt
./0-requisitos.sh: no cambié nada
```

El 2 y el 3 necesitaron varias corridas para mostrar lo mismo. Sus límites:

- Mira los permisos de «las demás cuentas», que es la clase que le toca a `www-data` si no es la dueña ni está en el grupo. Con otros dueños puede avisar de más.
- Puede avisar por una línea comentada, y no encuentra un puerto ocupado por **otro programa**: eso lo muestra `sudo ss -ltnp`. No lo puse en el script porque en la segunda corrida el que ocupa el puerto es nginx, y hay que saber distinguirlo. Por eso lo pide la hoja, la primera vez y antes del 0.
- Que no encuentre faltas no prueba que no haya otras: revisa las que ya aprendimos. La próxima se agrega acá.

**Lo que cambia en `ORDEN.md`.** El resto queda igual:

```text
Antes de empezar, en una máquina nueva
- Debian 13 sin escritorio, con red y una cuenta que pueda usar sudo.
  Al instalar, no marcar «servidor web».
- Los cuatro scripts y la lista de Marta, copiados a una carpeta propia.
  Si llegan sin permiso de ejecución: chmod u+x *.sh
- La lista la da Marta. Desde esa carpeta:
    sudo mkdir -p /srv/ferreteria/precios
    sudo cp lista.txt /srv/ferreteria/precios/lista.txt
    sudo chmod 751 /srv/ferreteria
    sudo chmod 755 /srv/ferreteria/precios
    sudo chmod 644 /srv/ferreteria/precios/lista.txt

Para ensayar, sin sudo y sin tocar el servidor
1. El imitador de la práctica, en /tmp/imita con sus tres nombres. La máquina nueva:
     mkdir -p /tmp/otra/etc /tmp/otra/srv
     chmod 755 /tmp/otra /tmp/otra/srv
2. Una lista de prueba, en una carpeta aparte para no pisar la de Marta:
     mkdir -p ~/ensayo; cp *.sh ~/ensayo; cd ~/ensayo
     echo "martillo 9800" > lista.txt
   Después, los mismos cinco comandos de la lista, sin sudo y con /tmp/otra adelante
   de las rutas que empiezan con /srv.
3. ./0-requisitos.sh /tmp/otra 8080
4. En lugar del 1:
     mkdir -p /tmp/otra/etc/nginx/sites-available /tmp/otra/etc/nginx/sites-enabled
     echo "server {
         listen 80;
         root /var/www/html;
     }" > /tmp/otra/etc/nginx/sites-available/default
     ln -s /tmp/otra/etc/nginx/sites-available/default /tmp/otra/etc/nginx/sites-enabled/default
5. ./2-sitio.sh /tmp/otra 8080
6. OTRA=/tmp/otra PATH="/tmp/imita:$PATH" ./3-servicio.sh 8080
7. OTRA=/tmp/otra PATH="/tmp/imita:$PATH" curl -fsS http://127.0.0.1:8080/lista.txt | cmp - lista.txt
   No escribe nada: es la misma lista.

Orden en el servidor, desde la carpeta propia y no desde ~/ensayo,
uno por vez y mirando el código
Solo la primera vez, antes de todo: sudo ss -ltnp no muestra el 8080.
En las siguientes, el que lo tiene es nginx.
0. sudo ./0-requisitos.sh / 8080
1. sudo ./1-paquetes.sh
2. sudo ./2-sitio.sh / 8080
3. sudo ./3-servicio.sh 8080       con el mismo puerto que el 0 y el 2

Qué se espera al final
- Los cuatro salen con 0.                                [0, 2 y 3, vistos en el ensayo]
- curl -s http://127.0.0.1:8080/lista.txt | cmp - lista.txt
  no escribe nada: es la lista de Marta.                [falta comprobar]
- ss -ltn no muestra el puerto 80.                       [falta comprobar]
```

Los comandos de la lista también podrían ir en un script propio. Es defendible: se repiten igual en cada máquina. Lo que no conviene es que un script **invente** la lista.

**Empezando de cero**, con esa hoja, el 0, el 2 y el 3 salieron con 0 y `cmp` no escribió nada: el pedido entregó `martillo 9800`, igual que la lista de prueba. El hash del archivo del sitio empieza con `a3dba4b84748`, como en las clases 13 y 14. Prueba que, con el mismo puerto, el 2 escribió lo mismo en otra carpeta. No prueba nada de los enlaces, de los permisos, de la lista ni de nginx: el hash es de un solo archivo.

## 4. Dos máquinas que no son iguales

**1. Los grupos.**

- **Propias de cada máquina:** `hostname`, `hosts`, `machine-id`, `fstab`, que nombra sus particiones, y los archivos de las cuentas, que tienen otras contraseñas.
- **La primera tenía de más:** `strace` y los otros programas, `sueldos.txt`, `stock.txt`, `pedidos` y las cuentas de la clase 9. Para publicar la lista no hacen falta, y es mejor que los sueldos no estén en un servidor que no los usa.
- **Cambian el resultado:** `apache2`, con su servicio y el puerto 80.
- **La dudosa: el dueño.** Con 751, 755 y 644, `www-data` lee igual sea de marta o de root: hoy no cambia lo que se publica. Pero si Marta tiene que editar la lista, en la segunda no puede. Depende de para qué se monta, y hay que preguntarlo.
- **El enlace de `nginx.service`:** cambia el texto y no el resultado; en Debian 13 los dos caminos llevan al mismo archivo. Según el código, la instalación del paquete lo crea hacia `/lib` y `systemctl enable`, hacia `/usr/lib`. En la primera se rehízo a mano en la clase 13; en la segunda quedó el de la instalación. Va mejor en el primer grupo: viene de la historia de cada máquina.

**2. El informe.** La evidencia sostiene que los cuatro llegaron al final y que el 8080 entrega un `lista.txt`. «Igual» no: la comparación muestra un segundo servidor web, abierto en todas las direcciones, que en la primera no está. Ninguno de los cuatro scripts mira eso.

**3. La línea** es `Not attempting to start NGINX, port 80 is already in use.` El paquete la escribe y termina bien: se instaló, que es lo que le pidieron. El 1 repite ese 0. Después el 3 arranca nginx, que ya no usa el 80, y todo parece normal.

**4. Que no figure** quiere decir que el archivo está en las dos con el mismo contenido, los mismos permisos y el mismo dueño, o que no está en ninguna. El `cambiado` del 2 descarta lo segundo.

**5. No.** `etc-contenido.txt` mira `/etc`, y `permisos.txt` no dice qué hay adentro. Las dos listas pueden tener precios distintos y la comparación daría lo mismo. Falta `cksum /srv/ferreteria/precios/lista.txt` en cada una, o comparar cada una con el original de Marta.

**6. Qué cambiar, en orden.** Primero la hoja: «no marcar servidor web» al instalar, y mirar `ss -ltn` al final. Después, empezar de cero desde una instalación sin apache2. Los scripts pueden quedar igual. Sacar apache2 a mano arregla esta máquina; sirve si es la que se va a usar, y no reemplaza la prueba. También es defendible que el 0 compruebe que el 80 esté libre, solo antes de la primera vez.

## 5. El horario de Iván

**Qué falló.** El `cp`. El script arma el nombre del origen con el del equipo: en `recepcion` busca `recepcion.txt`, y en `recepcion-2`, `recepcion-2.txt`, que nadie creó. Salió con 0 porque ningún paso corta y el último comando es un `echo`, que siempre anda.

**Qué se ve.** Un horario **viejo**, o al menos no el que se quiso publicar. El `cp` no copió nada y, sin embargo, `chmod` no protestó y nginx da 200: en ese lugar ya había un `horarios.txt`. De quién es y de cuándo, no se puede saber con este registro. Es peor que un 404, porque nadie se entera.

**Las tres frases.**

1. «Protestó porque ya estaba»: falsa. El mensaje nombra el **origen**, no el destino, y dice que no existe. `cp` reemplaza un destino que ya está, sin avisar.
2. «Salió con 0 y da 200, así que está publicado»: no se sigue. El 0 es del `echo`. El 200 dice que hay un archivo con ese nombre.
3. «Le pongo `recepcion` a la máquina nueva»: haría andar el script, y por eso engaña. Deja dos equipos con el mismo nombre y el problema intacto para la próxima. Es corregir la máquina en lugar del paso.

**El arreglo.** El origen pasa a ser un parámetro, cada paso corta y al final se compara:

```bash
#!/bin/bash
# publicar.sh: pone un archivo de horarios en la carpeta que publica nginx.
# Uso: publicar.sh RAIZ ORIGEN
if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ ORIGEN (RAIZ empieza con /)" >&2
  exit 2
fi
raiz="${1%/}"
origen="$2"
destino="$raiz/srv/turnos/publico/horarios.txt"
if [ ! -f "$origen" ]; then
  echo "$0: falta $origen, o no lo puedo ver. No cambié nada." >&2
  exit 1
fi
mkdir -p "$raiz/srv/turnos/publico" || exit 1
cp "$origen" "$destino" || exit 1
chmod 644 "$destino" || exit 1
cmp "$origen" "$destino" || exit 1
echo "listo: $destino es igual a $origen"
```

Se usa así: `sudo ./publicar.sh / /home/ivan/horarios/recepcion.txt`. `cmp` sale con 0 si los dos archivos son iguales. Eso muestra que el archivo publicado es el elegido; para saber si es el de marzo hay que abrirlo. Falta además pedirlo por el 8082 y compararlo. También vale dejar el nombre fijo, `recepcion.txt`, si el archivo es siempre el mismo: lo que no puede es depender de la máquina. El arreglo es el mínimo: no mira si el destino es un enlace, como hace el 2.

En una prueba propia, con un origen que no existe sale con 1 y no toca lo que había; con uno que sí, sale con 0 y los dos quedan iguales.

**La prueba más corta en la primera máquina.** Poner adelante en `PATH`, como con el imitador, un `hostname` que escriba `otra-maquina`, y correrlo sobre `/tmp/otra`, vacía. El `cp` busca `otra-maquina.txt`, no lo encuentra, y el script dice `listo` y sale con 0. Muestra las dos cosas, de qué depende y que no corta, sin mover ningún archivo que se use. Leerlo también sirve: `hostname` y `/home/ivan` son dos datos de una máquina escritos adentro.

**Por qué no llamarlo sin argumentos ni con `/`.** En los dos casos la raíz queda vacía y el destino es el `/srv` de verdad.

> **Fuente:** `-prune` y `-perm`, de [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); el 126 y el 127, de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); qué hace el paquete si el 80 está ocupado, de [nginx.postinst](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx.postinst/); adónde lleva el enlace de `nginx.service`, de [deb-systemd-helper](https://sources.debian.org/src/init-system-helpers/1.69~deb13u1/script/deb-systemd-helper/), de Debian 13, y de [install.c](https://github.com/systemd/systemd/blob/v257/src/shared/install.c), de systemd 257; el aviso de los dos sitios, de [ngx_http.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http.c); el párrafo sobre los códigos, de «Shell Scripting» en [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), CC BY-NC-SA 4.0. Todo eso solo se enlaza. Los scripts, las salidas y el razonamiento son propios.
