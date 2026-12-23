# El taller de organillos

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el `README.md` del laboratorio y los manuales `wg(8)`, `nft(8)` y `sshd(8)`. Sirve para buscar cómo se escribe algo, no para que te den la respuesta. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

Son 180 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». El mejor corte es después de la parte 3, y la 6, que va sin ayuda, conviene hacerla otro día.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/seguridad-redes/labs/06-acceso-remoto
python3 tunel.py
bash preparar.sh
```

La segunda orden muestra las que vas a usar. La tercera arma `trabajo/` con cuatro archivos para completar. `tunel.py` lee archivos y **calcula, no observa:** no abre conexiones y no usa WireGuard, `nft` ni SSH. Junto a cada resultado anotá «calculado por un programa».

**Solo sobre lo tuyo.** Las redes, las claves y las personas de esta práctica son inventadas. No pruebes nada de esto contra equipos ajenos ni uses estas claves en un equipo de verdad.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `tunel.py` nombra una línea del archivo, esa línea está mal escrita o usa algo que el programa no conoce. El `README.md` dice qué entiende. Que no lo conozca no quiere decir que esté mal: escribilo con las palabras de esa lista.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre: ahí están tus respuestas.
- Si no tenés Bash, usá `python3 tunel.py preparar` y `python3 tunel.py comprobar` con `paquetes`, `filtro`, `baja` o `ssh`.

## 1. Qué dice WireGuard, con sus palabras (20 min)

Abrí la [página de WireGuard](https://www.wireguard.com/), en inglés, y leé «Cryptokey Routing», con sus dos configuraciones de ejemplo.

1. Para cada idea, decí si la sección la sostiene. Si es que sí, copiá las cinco o seis palabras en inglés que la muestran. **Dos de las cinco no están:**
   - a) Al mandar, la lista de direcciones permitidas funciona como una tabla de rutas.
   - b) Al recibir, esa misma lista funciona como un control de acceso.
   - c) La lista dice a qué servicios de la red puede entrar cada peer.
   - d) Un filtro puede preguntar «¿viene de esta IP, por esta interfaz?» y confiar en la respuesta.
   - e) Si se pierde un equipo, su clave deja de valer sola después de un tiempo.
2. La sección dice que quien administra no necesita extensiones complicadas del firewall. ¿Dice que no necesita un firewall? Citá la frase.
3. En el ejemplo del servidor, ¿qué pasa si el peer `gN65…` manda un paquete con origen `10.192.122.4`? ¿Qué línea lo decide?

Si la página no abre, hacé el punto 3 con esta configuración: el peer `gN65…` tiene `AllowedIPs = 10.10.10.230/32`, y el `TrMv…`, `10.192.122.4/32, 192.168.0.0/16`. Anotá qué quedó sin cotejar.

**Para retomar:** guardá las cinco ideas con su cita.

## 2. A quién va cada paquete (30 min)

Caso ficticio. Un taller restaura organillos, los instrumentos de manivela que se tocaban en la calle. `irma` trabaja en la casa de quien es dueño del instrumento, `bruno` lleva las cuentas desde la suya y una `camioneta` va y viene con una tableta y una impresora de etiquetas. Los tres entran al taller por WireGuard. En `organillos/` están:

| Archivo | Qué es |
| --- | --- |
| `red.txt` | las interfaces del router, los equipos y los tres peers |
| `permisos.txt` | lo que tiene que pasar |
| `wg0.conf` | el túnel, en el router |
| `paquetes.txt` | diez paquetes: cinco que salen por `wg0` y cinco que entran |

1. **En papel**, hacé la tabla del túnel: cada peer con sus direcciones, por IPv4 y por IPv6. Uno tiene una red `/28`. ¿Cuál es la primera dirección de esa red y cuál la última?
2. Completá `trabajo/paquetes.txt`. Para los que salen, a qué peer van, o `nadie`. Para los que entran, `acepta` o `descarta`: solo lo que hace el túnel, sin pensar todavía en el filtro.
3. Anotá cuántos esperás tener bien y corré `bash check.sh paquetes`. Dice cuáles no, no por qué. Para mirar uno:

   ```sh
   python3 tunel.py sale organillos 10.61.40.5
   python3 tunel.py entra organillos irma 10.61.99.11
   ```

   La primera lleva el caso y el destino. La segunda, el caso, el peer con cuya clave llegó y el origen que trae adentro.
4. El paquete **i** trae una dirección que no es de nadie del taller. ¿De dónde pudo salir, sin mala intención de nadie?
5. Alguien lee el paquete **h**, ve `acepta` y dice: «entonces la impresora puede entrar a `cuentas`». ¿Qué le falta mirar?

**Para retomar:** guardá tu tabla del túnel y `trabajo/paquetes.txt`.

## 3. Cada persona, en un solo servicio (45 min)

`trabajo/filtro.nft` es el filtro del router, a medio hacer. La cadena `input` está terminada. En `forward` hay cinco reglas: la 1, la 2 y la 3 también están bien, y la 5 es la de `irma`, por IPv4.

1. **La prueba, antes.** `organillos/conexiones.txt` tiene 20 conexiones: 8 que tienen que pasar y 12 que no. Leelo y predecí cuáles salen mal con el filtro como está. Después:

   ```sh
   python3 tunel.py probar organillos
   ```

   Cada renglón dice quién decidió: el túnel, o el filtro con qué regla.
2. ¿Qué regla dejó pasar a `irma` hasta `dibujos`? ¿Era la que esperabas? ¿Qué cambiaría si agregaras las que faltan **sin tocar nada más**?
3. Dejá en `forward` solo lo que pide `permisos.txt`, por IPv4 y por IPv6. La de `bruno` por IPv4 va empezada:

   ```text
   iifname "wg0" ip saddr 10.61.99.12 ip daddr … tcp dport … counter accept comment "T2 bruno"
   ```

   `counter` cuenta los paquetes que decide la regla y `comment` guarda una nota junto a ella. No cambian qué pasa.
4. **Antes de comprobar**, elegí una conexión necesaria y una que no, y escribí qué regla decide cada una.
5. Corré `bash check.sh filtro`. Contesta dos cosas: si todo lo de la tabla pasa y si pasa algo más. No dice cómo arreglarlo.
6. Corregí **una cosa por vez**. Para ver quién decidió una conexión, con tu archivo:

   ```sh
   python3 tunel.py conecta organillos irma 10.61.99.11 10.61.30.12 8443 organillos/wg0.conf trabajo/filtro.nft
   ```

   Lleva el caso, quién la manda, el origen, el destino, el puerto, la configuración del túnel y el filtro. Si el mismo renglón falla tres veces, dejalo escrito con lo que probaste: también se entrega.
7. Repetí la prueba del punto 1 con tu filtro: `python3 tunel.py probar organillos organillos/wg0.conf trabajo/filtro.nft`. Fijate en la 17 y la 18: las dos traen una dirección ajena. ¿Quién frena cada una?
8. Hacé una copia de tu filtro, sacale `iifname "wg0"` a una regla y mirá con `conecta` qué pasa si la conexión viene de `afuera` con la dirección de esa persona.

**Lo que este resultado no demuestra.** `check.sh` prueba un ejemplo de cada clase de conexión que tus reglas, la tabla y el túnel distinguen. No mira el `ping`, no sabe si `nft` acepta el archivo ni si cada servicio pide además su propia contraseña.

**Para retomar:** guardá qué te hizo corregirlo y una copia de `trabajo/filtro.nft` con otro nombre: en la parte 4 lo vas a cambiar.

## 4. Se perdió una notebook (25 min)

Es de `bruno`. No sabe dónde la dejó. Hasta que tenga otra, no va a trabajar a distancia.

1. Antes de tocar nada, escribí qué cortarías primero y por qué, y qué conexiones tienen que seguir andando después.
2. Hacé la baja en `trabajo/wg0.conf` y en `trabajo/filtro.nft`. Corré `bash check.sh baja` y después la lista entera. `sin-bruno` avisa que ahora las suyas no tienen que pasar:

   ```sh
   python3 tunel.py probar organillos trabajo/wg0.conf trabajo/filtro.nft sin-bruno
   ```

3. Esos archivos no son el router andando. Escribí la orden exacta que saca a `bruno` de la interfaz en uso, qué hace cada palabra y con qué orden mirás que ya no esté. Guardala en tus notas: acá no hay dónde correrla.
4. Probá las dos bajas a medias, con `conecta` y el camino a `cuentas`: solo el filtro nuevo con el túnel de antes (`organillos/wg0.conf`), y solo el túnel nuevo con la copia de tu filtro de la parte 3. ¿Las dos frenan una conexión **nueva**? ¿En qué se diferencian para una que ya estaba abierta, y para quien reciba esa dirección el año que viene?
5. ¿Hay que cambiar algo en la notebook de `irma` o en la tableta? ¿Y qué más había en la que se perdió?

**Para retomar:** guardá los dos archivos y tu orden.

## 5. La otra puerta: SSH (30 min)

Dos proveedores no usan el túnel. Entran por SSH a la cuenta `visitas` del servidor `puente` y desde ahí llegan, con una redirección, a lo que necesitan: `fuelles`, a `piezas`, TCP 8080; `rodillos`, a `dibujos`, TCP 8443. `ssh/authorized_keys` tiene las dos líneas, y `ssh/salidas.txt`, un ensayo con ellas en un servidor de SSH de verdad.

1. Leé solo `ssh/authorized_keys`. ¿Cuál de las dos parece más limitada? Escribí a qué puede llegar cada una.
2. Abrí `ssh/salidas.txt`. En el ensayo todo corrió en una sola máquina, y cada equipo es una dirección `127.0.30.x`: `piezas`, que es `10.61.30.13`, ahí es `127.0.30.13`. ¿Cuál deja redirigir a cualquier servicio? Citá el renglón que lo muestra y el que muestra que la otra no.
3. Mirá la lista de `ss` del ensayo, que muestra las conexiones abiertas. `127.0.50.7` hace de proveedor. La otra la abrió `sshd`, en `puente`; la nota de abajo de la lista explica por qué ahí sale de `127.0.0.1`. ¿Cuál de las dos ve el router del taller, que está entre internet y `puente`? ¿Por qué el filtro de la parte 3 no puede frenar la otra?
4. Corregí la línea de `fuelles` en `trabajo/authorized_keys`: solo `piezas`, TCP 8080, y nada más. No cambies la clave ni la otra línea. Predecí, y comprobá con `bash check.sh ssh`. Para preguntar por un destino:

   ```sh
   python3 tunel.py redirige trabajo/authorized_keys fuelles 10.61.30.12 8443
   ```

5. ¿Qué deja sin limitar `permitopen`? Buscalo al final de `salidas.txt`. ¿Qué lo cierra?

**Para retomar:** guardá tu línea y tus tres citas.

### Optativo: el túnel en tu máquina virtual

Son unos 40 minutos más, que **no están** en los 180. **Este laboratorio todavía no se corrió:** `laboratorio.sh` y sus órdenes se escribieron con la documentación, y no hay una salida de referencia. Necesitás Linux, `sudo`, `iproute2`, `procps`, `nftables`, `wireguard-tools` y Python. Leé el script antes de darle `sudo`: arma el router y los tres equipos con network namespaces, que son redes separadas dentro de la misma máquina, y genera claves nuevas que se borran con ellos. No las uses para otra cosa.

1. `sudo bash laboratorio.sh armar`. Muestra la clave pública de cada peer: son las de esta vez, no las de `wg0.conf`.
2. `sudo bash laboratorio.sh probar`, todavía sin filtro. Las que no tenían que pasar salen `MAL`: es la prueba de control. Si una necesaria no abre, buscá por qué antes de seguir.
3. `sudo bash laboratorio.sh cargar trabajo/filtro.nft`, o la copia que guardaste en la parte 3, y `probar` otra vez.
4. Sacá a `bruno` de la interfaz, con la clave que mostró `armar`: `sudo ip netns exec sr06-r1 wg set wg0 peer 'CLAVE' remove`. Predecí y corré `sudo bash laboratorio.sh probar sin-bruno`.
5. `sudo bash laboratorio.sh ver` muestra el túnel y el filtro del router. ¿Quedó algo de `bruno`?
6. `sudo bash laboratorio.sh borrar`. Corré esto también si algo se cortó a la mitad.

`probar` saltea lo que viene de afuera y lo que usa una dirección ajena: eso queda solo calculado.

## 6. El informe del taller de mármol (30 min)

**Sin ayuda** y sin correr `tunel.py` hasta el final. Caso ficticio.

Un taller corta mármol. En `servicios` están `cortes` (`10.72.30.11`), `facturas` (`10.72.30.12`), `panel` (`10.72.30.13`), que muestra y **detiene** las máquinas, y `entrada` (`10.72.30.20`), con SSH. Esto es lo que hace falta:

| Fila | Desde | Hacia | Puerto |
| --- | --- | --- | --- |
| M1 | `gerardo` | `cortes` | TCP 8443 |
| M2 | `nora` | `facturas` | TCP 8443 |
| M3 | afuera | `entrada` | TCP 22, la empresa que mantiene las sierras |

Ayer se perdió la tableta de la grúa, que usaba `panel`. Este es el archivo `wg0.conf` después del cambio de ayer:

```text
[Peer]                                                        # gerardo
PublicKey = GERARDO/clave/inventada/para/la/clase/////0=
AllowedIPs = 10.72.99.0/24

[Peer]                                                        # nora
PublicKey = NORA/clave/inventada/para/la/clase////////0=
AllowedIPs = 10.72.99.12/32
```

Esto contesta hoy el router a `sudo wg show wg0 allowed-ips` (salida inventada, con la forma que tiene la orden):

```text
GERARDO/clave/inventada/para/la/clase/////0=	10.72.99.0/24
NORA/clave/inventada/para/la/clase////////0=	10.72.99.12/32
GRUA/clave/inventada/para/la/clase////////0=	10.72.99.13/32
```

El filtro de `forward`, con política `drop`:

```text
ct state established,related accept                                             # 1
iifname "wg0" ip saddr 10.72.99.11 ip daddr 10.72.30.11 tcp dport 8443 accept   # 2
iifname "wg0" ip saddr 10.72.99.12 ip daddr 10.72.30.12 tcp dport 8443 accept   # 3
iifname "wg0" ip saddr 10.72.99.13 ip daddr 10.72.30.13 tcp dport 8080 accept   # 4
iifname "afuera" ip daddr 10.72.30.20 tcp dport 22 accept                       # 5
```

Y la línea de la empresa de las sierras en `entrada`, que tiene que servir solo para mirar `panel`, TCP 8080:

```text
restrict,port-forwarding ecdsa-sha2-nistp384 AAAA… sierras
```

Quien hizo el cambio entregó este informe:

> 1. Borré el bloque de la grúa de `wg0.conf`. La tableta perdida ya no entra.
> 2. Nora llega a `facturas` y no a `cortes`. Lo probé con dos conexiones nuevas desde su notebook.
> 3. La regla 4 quedó, pero no molesta: sin la clave de la grúa, nadie puede usar la dirección `10.72.99.13`.
> 4. La empresa de las sierras solo puede llegar a `entrada`: la regla 5 le abre ese equipo y el puerto 22, y nada más.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- qué pasa **hoy** y qué va a pasar cuando el router se reinicie y lea el archivo, si nadie cambia nada más. Mirá las dos veces quién puede llegar a `panel`;
- los cambios que harías, **en orden**, con la prueba que harías después de cada uno, desde dónde, y qué esperás ver;
- qué te haría tirar tu explicación a la basura y qué no podés saber con lo que hay acá.

Recién entonces corré las dos y compará. `en-uso.conf` es lo que mostró `wg show`:

```sh
python3 tunel.py probar marmol marmol/en-uso.conf marmol/filtro.nft
python3 tunel.py probar marmol
```

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** «Cryptokey Routing», en la [página de WireGuard](https://www.wireguard.com/). La forma de las órdenes y de `wg show`, de [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); la de las reglas, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html); las opciones de cada línea, de [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). Las órdenes del laboratorio optativo, además, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html) e [ip-link(8)](https://manpages.debian.org/trixie/iproute2/ip-link.8.en.html). Todas solo se enlazan. Los casos, las claves, las tablas y el programa son propios.
