# El inventario del criadero

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase y los manuales. Sirven para entender una opción o un mensaje, no para que te den la respuesta. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Qué hace falta.** Papel, un editor de texto y, para comprobar, Python 3.8 o más nuevo. No hace falta máquina virtual ni permisos de administrador: los archivos ya están guardados. Solo la parte 1 tiene un paso para hacer en un Linux propio, con las salidas guardadas para quien no lo tenga.

Son 150 minutos en cinco partes. Podés cortar al final de cualquiera y seguir otro día.

**La red.** Caso ficticio. Un criadero de truchas tiene un galpón con equipos que miden el oxígeno de los estanques, guardan planillas y pesan los lotes. La oficina está en otra subred, del otro lado del router. La red, las personas y los archivos son inventados.

| Archivo de `red/` | Qué es |
| --- | --- |
| `plano.txt` | Los equipos del galpón que alguien anotó, con dirección, MAC y dueño |
| `tareas.txt` | Quién usa qué, según las personas que trabajan ahí |
| `ss/*.txt` | Lo que mostró `sudo ss -ltunp` en cada equipo donde se puede entrar |
| `dhcp.leases` | Los préstamos de direcciones del router |
| `vecinos.txt` | La tabla de vecinos del router, del lado del galpón |
| `intentos.txt` | Lo que contestó cada puerto TCP al probarlo desde la oficina |

Descargá el material con `git clone https://github.com/pathsto/ciberseguridad.git`, si todavía no lo tenés. Desde la carpeta `ciberseguridad`:

```sh
cd tramos/seguridad-redes/labs/01-inventario
bash preparar.sh
```

Eso crea `trabajo/`, donde vas a escribir. **Sin Bash:** `python3 red.py armar`. **Sin Python:** leé los archivos en [la carpeta `red/` del repositorio](https://github.com/pathsto/ciberseguridad/tree/main/tramos/seguridad-redes/labs/01-inventario/red), trabajá en papel, salteá la parte 4 y compará con la solución cuando hayas guardado lo tuyo.

## 1. Qué muestra cada opción (25 min)

1. Abrí [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), en inglés. Buscá en «OPTIONS» las opciones `-l`, `-t`, `-u`, `-n` y `-p`. Para cada una copiá la frase corta del manual y escribí con tus palabras qué pide.
2. Con eso, contestá:
   - ¿Qué verías si te olvidás de la `-l`? ¿Por qué ese listado no sirve para un inventario?
   - ¿Qué cambia en la columna de la dirección si te olvidás de la `-n`?
3. **Predicción.** Vas a correr `ss -ltunp` sin `sudo`, con un programa tuyo escuchando. ¿Qué va a mostrar la última columna para tu programa? ¿Y para uno del sistema, como `sshd`?
4. **En un Linux propio**, como la máquina virtual de Arquitectura, con dos terminales:

   ```sh
   python3 -m http.server 8080 --bind 127.0.0.1   # terminal 1
   ss -ltunp                                      # terminal 2
   sudo ss -ltunp                                 # terminal 2
   ```

   Cerrá el servidor con Ctrl+C. Si dice `Address already in use`, usá otro número, como 8099. Si `ss` no se encuentra, estás en un sistema que no es Linux: usá el listado A, del final.
5. Elegí tres renglones del listado y escribí desde dónde se alcanza cada uno.

**Para retomar:** guardá las cinco definiciones y lo que pasó con la última columna.

## 2. Quién está en la red (25 min)

1. Leé `red/plano.txt`. Mirá la fecha.
2. **Predicción.** Sin abrir los otros archivos: ¿qué equipos del plano esperás encontrar en los préstamos de DHCP y cuáles no? ¿Por qué?
3. Abrí `red/dhcp.leases` y `red/vecinos.txt`. Armá una tabla con una fila por **MAC**: qué dirección tiene en el plano, en los préstamos y en los vecinos. Donde no aparece, poné una raya.
4. Marcá las filas donde algo no coincide. Hay un equipo que no figura en el plano y otro que sí figura, con un dato viejo. Escribí cuál es cuál y en qué te apoyaste.
5. Del equipo que falta en el plano, escribí en dos columnas lo que **está probado** y lo que **no se sabe**. Poné su nombre en la que corresponda.
6. Completá en `trabajo/hallazgos.txt` los renglones «equipo sin plano» y «cambió de dirección».

**Para retomar:** guardá la tabla por MAC.

## 3. El inventario (50 min)

1. Abrí los cuatro archivos de `red/ss/`. En `trabajo/inventario.txt` escribí un renglón por **servicio**, con cinco campos separados por `|`. El primero ya está:

   ```text
   # equipo | puerto | alcance (local o red) | tareas (T1 T2, o nadie) | dueño
   router | tcp/22 | red | T6 | Irma
   ```

   - **Un servicio, un renglón**, aunque escuche en varias direcciones. DNS por UDP y por TCP son dos: `udp/53` y `tcp/53`.
   - **Alcance:** `local` si todas sus direcciones son de la propia máquina; `red` si alguna se alcanza desde otro equipo.
   - **Tareas:** los números de `red/tareas.txt` que lo usan, o `nadie`.
   - **Dueño:** el del equipo, según el plano.
2. **Predicción.** Sin abrir `red/intentos.txt`, anotá en papel, para cada servicio TCP, qué esperás que haya contestado desde la oficina: abierto, rechazado o sin respuesta.
3. Abrí `red/intentos.txt` y compará. En un caso, lo que dice `ss` y lo que se ve desde la oficina parecen contradecirse. Escribí dos explicaciones posibles y qué prueba, hecha desde qué equipo, las separaría.
4. ¿Qué servicios de tu inventario no se probaron con esos intentos? ¿Y qué equipos? Mirá de dónde salieron las direcciones.
5. Completá el renglón «servicio sin uso» en `trabajo/hallazgos.txt`: el que se alcanza desde la red y ninguna tarea usa. Pide los dos archivos donde se lo ve funcionando.
6. Hay otro servicio que nadie usa. ¿Por qué no va en ese renglón?
7. Antes de correr el verificador, anotá en qué renglón tenés más dudas. Después:

   ```sh
   bash check.sh
   ```

   Dice qué renglón no coincide con los archivos, sin dar la respuesta. **Sin Bash:** `python3 red.py revisar clase`. Si dice que no pudo leer un renglón, mirá que tenga los cinco campos.
8. Los sensores no están en `ss/`. Escribí qué falta averiguar de ellos y a quién se lo preguntarías.

**Para retomar:** guardá los dos archivos de `trabajo/`.

## 4. Una red nueva (25 min)

`preparar.sh` armó también `trabajo/ronda/`, con otra parte del criadero: dos equipos con `ss`, dos termómetros y uno que nadie anotó. Está sorteada: la tuya es distinta de la de otra persona.

1. Completá `trabajo/ronda/inventario.txt` y `trabajo/ronda/hallazgos.txt`. Esta vez, sin mirar la parte 3.
2. Anotá qué servicio te hizo dudar más y qué archivo lo resolvió.
3. Corré `bash check.sh ronda`, o `python3 red.py revisar ronda`. Si algo no coincide, encontrá primero **qué archivo leíste mal** y después corregí.

El verificador compara con los archivos. No sabe si el plano dice la verdad ni si la lista de tareas está completa.

**Para retomar:** guardá la carpeta `trabajo/ronda/`.

## 5. Qué hacer con cada cosa (25 min)

Sin ayuda: ni textos ni manuales.

1. **El servicio que sobra en el criadero.** Escribí un plan de cinco renglones: a quién le preguntás y qué, qué anotás antes, qué comando corrés, cómo comprobás que quedó apagado y cómo volvés atrás. El servicio se llama igual que el programa.
2. **El equipo sin plano.** Escribí el primer paso que darías hoy y qué respuesta te haría desconectarlo.
3. **Un caso nuevo**, también ficticio. Un club de radioaficionados tiene un servidor, `bitacora`, y un equipo junto a la torre, `antena`. Los dos están en la misma subred y son de Noe. La oficina está en otra.

   Plano: `bitacora`, 192.168.90.10, MAC 02:00:00:90:00:10. `antena`, 192.168.90.20, MAC 02:00:00:90:00:20.

   `sudo ss -ltunp` en `bitacora`, sin las columnas de las colas:

   ```text
   Netid State  Local Address:Port Peer Address:Port Process
   tcp   LISTEN     127.0.0.1:6379      0.0.0.0:*    users:(("redis-server",pid=640,fd=6))
   tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=655,fd=6))
   tcp   LISTEN 192.168.90.10:873       0.0.0.0:*    users:(("rsync",pid=702,fd=5))
   tcp   LISTEN             *:3000            *:*    users:(("grafana",pid=731,fd=8))
   ```

   Tareas de los últimos doce meses, revisadas por todo el club: `antena` manda su copia por rsync a `bitacora` una vez por mes; el programa de `bitacora` guarda datos en redis; Noe administra `bitacora` por SSH desde la oficina.

   Intentos desde la oficina: 22, `succeeded!`; 873, `succeeded!`; 3000, `timed out`; 6379, `Connection refused`.

   Préstamos de DHCP: solo `antena`. Vecinos del router en esa subred:

   ```text
   192.168.90.20 lladdr 02:00:00:90:00:20 REACHABLE
   192.168.90.66 lladdr 02:00:00:90:00:e1 REACHABLE
   192.168.90.10 lladdr 02:00:00:90:00:10 STALE
   ```

   Alguien del club escribió: «El 3000 no preocupa, porque desde la oficina no contesta. Lo urgente es apagar rsync: es viejo, está a la vista y se usa una vez por mes. Y en DHCP no hay nadie de más, así que los equipos son los que están en el plano».

   Entregá tu dictamen: qué se sostiene y qué no, qué harías con cada servicio y en qué orden, y qué dato te haría cambiar de idea.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Listado

**Listado A.** Renglones reales de `ss -ltunp` en Debian 13 (`ss` de iproute2 6.15.0), en un contenedor armado para preparar esta clase. En el contenedor corrían varios servicios de prueba; quedan tres renglones. Un usuario común, que había abierto el 8080:

```text
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*
tcp   LISTEN 0      4096       127.0.0.1:631       0.0.0.0:*
tcp   LISTEN 0      5            0.0.0.0:8080      0.0.0.0:*    users:(("python3",pid=72,fd=3))
```

Los dos primeros, vistos por el administrador en el mismo momento:

```text
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=12,fd=6))
tcp   LISTEN 0      4096       127.0.0.1:631       0.0.0.0:*    users:(("cupsd",pid=23,fd=6))
```

Ese 8080 se abrió sin `--bind`, y por eso dice `0.0.0.0`. El título de la última columna sale pegado al anterior: es así.

> **Fuente:** las opciones de la parte 1, de [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), solo enlace. Las salidas del listado A son propias. Los archivos de `red/` se escribieron para la clase con el formato que dieron `ss`, `ip neigh` y `nc` en Debian 13, y el de los préstamos, con el del [código de `dnsmasq`](https://thekelleys.org.uk/gitweb/?p=dnsmasq.git;a=blob;f=src/lease.c). Las consignas y los casos son propios.
