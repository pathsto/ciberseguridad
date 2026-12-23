# De dónde sale y hasta dónde llega

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las páginas de manual (`man ip-address`, `man ip-neighbour`, `man tcpdump`) y las fuentes de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**: solo la tabla de líneas del `README.md` del laboratorio. Todo es gratis y sin cuenta.

Son 170 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/06-ipv6
python3 red6.py
```

La última orden muestra las que vas a usar. `red6.py` lee redes escritas en archivos y aplica las reglas de la clase. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora.

**Elegí una vía** para la primera mitad de la parte 4 y anotala. Lo demás es igual para las dos:

- **Con máquina virtual:** la tuya, con Linux, `sudo`, `iproute2`, `ping`, `tcpdump` y `radvd`. Armás la red de verdad, con network namespaces.
- **Sin máquina virtual:** la misma red en un archivo. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `red6.py` nombra una línea del archivo, esa línea está mal escrita. Corregila o volvé a copiar el original.
- Si `laboratorio.sh` falla, leé el mensaje. Si nombra `radvd.log`, abrilo **antes** de borrar. Después corré `sudo bash laboratorio.sh borrar`, también si lo cortaste con Ctrl+C. Si no lo podés resolver, seguí por la vía sin máquina virtual.
- Si volvés a armar la red, la captura que tenías se corta. Empezala de nuevo.

## 1. Los pasos en la fuente (20 min)

1. En el [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html), en inglés, leé el §4, «Protocol Overview», sin el §4.1. Con tus palabras, hacé una lista ordenada de lo que hace un equipo desde que se activa la interfaz hasta que tiene una global.
2. Contestá con el texto delante:
   - ¿Qué pasa si la link-local está repetida?
   - ¿Hay que esperar al router para armar la link-local? Buscá el último párrafo.
   - ¿El anuncio alcanza siempre para que el equipo arme una global? ¿De qué depende?
3. En el [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html), leé el §3, que son dos párrafos. ¿Qué recomienda hacer por defecto y qué recomienda no hacer? La palabra es `SHOULD`: ¿alcanza para afirmar qué hace tu computadora?

Si una página no abre, hacé la lista con la lectura 3 y anotá que quedó sin cotejar.

**Para retomar:** guardá la lista y tus respuestas.

## 2. Escribir y leer (30 min)

1. **A mano**, llevá estas seis a la forma fija. Al lado, anotá qué paso de la regla decidió.
   - `2001:0DB8:0020:0000:0000:0000:0000:0030`
   - `2001:0db8:0000:0000:0A00:0000:0000:0010`
   - `2001:0db8:0010:0000:9b07:0000:0000:0000`
   - `2001:0db8:0000:0042:0420:0011:0abc:0001`
   - `2001:db8::a:0:0:b`
   - `fe80:0:0:0:0:0:0:1`
2. Comprobá de a una:

   ```sh
   python3 red6.py escribir 2001:0DB8:0020:0000:0000:0000:0000:0030
   ```

3. **A mano**, armá la link-local de un equipo con la MAC `00:00:5e:00:53:30`, con la primera manera de la lectura 3. Comprobala con `python3 red6.py formar fe80::/64 mac 00:00:5e:00:53:30`.
4. **Una ronda nueva.** `bash preparar.sh` arma ocho ejercicios al azar en `trabajo/`. Leé `trabajo/ronda.txt` y completá `trabajo/respuestas.txt` a mano. En los tres últimos, contestá `si` o `no`: si esa dirección sale de **esa** MAC. Anotá cuántas esperás tener bien y corré `bash check.sh ronda`. Si no tenés Bash, usá `python3 red6.py preparar` y `python3 red6.py comprobar ronda`.

**Para retomar:** guardá tu ronda, con las que corregiste y en qué paso estuvo el error. Para otra ronda, cambiale el nombre a `trabajo`.

## 3. De dónde sale cada dirección (30 min)

1. Predecí, para cada par, si las dos partes finales van a ser iguales. Recién después corré las órdenes.

   | | Primera | Segunda |
   | --- | --- | --- |
   | A | `formar 2001:db8:10::/64 mac 00:00:5e:00:53:10` | `formar 2001:db8:20::/64 mac 00:00:5e:00:53:10` |
   | B | `formar 2001:db8:10::/64 estable eth0 clave-de-caja` | la misma orden, otra vez |
   | C | `formar 2001:db8:10::/64 estable eth0 clave-de-caja` | `formar 2001:db8:20::/64 estable eth0 clave-de-caja` |
   | D | `formar 2001:db8:10::/64 temporal` | la misma orden, otra vez |

   Cada una se corre así: `python3 red6.py formar 2001:db8:10::/64 mac 00:00:5e:00:53:10`.

2. Una computadora portátil se usa a la mañana en un bar y a la tarde en una biblioteca. Un sitio la ve en los dos lados. Con cada manera, ¿puede darse cuenta de que es la misma máquina **solo por la parte final**? Usá los pares que corresponden.
3. Abrí `redes/imprenta.txt`. El `README.md` del laboratorio explica cada tipo de línea. **Antes de correr nada**, escribí qué direcciones de IPv6 va a tener cada interfaz de la caja, de `r1` y del plotter, y de dónde sale cada una: a mano, con la MAC, estable y opaca, o temporal. No hace falta que calcules los hash: poné «hash».
4. Comprobá con `python3 red6.py direcciones redes/imprenta.txt caja`, y lo mismo con `r1` y `plotter`.
5. Contestá:
   - ¿Por qué `r1` no arma una global con el anuncio?
   - El plotter tiene dos globales. ¿Cuál pondrías en la configuración de la caja, y qué pasaría con la otra si se cambia la placa de red?

**Para retomar:** guardá la tabla de direcciones con su origen.

## 4. La imprenta sin IPv4 (50 min)

Son dos mitades de 25 minutos. Con máquina virtual, la primera lleva unos 45, sin contar la instalación: esos 20 de más son optativos y no están en los 170. Si querés acortar, dejá el punto 6 para otro día.

### Primera mitad, con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Todo queda adentro de `rd6-caja`, `rd6-r1` y `rd6-plotter`.

1. En la máquina, afuera del laboratorio, guardá `ip addr > antes.txt` e `ip -6 route >> antes.txt`.
2. Las MAC son las del archivo `redes/imprenta.txt`, pero acá las partes finales las forma el kernel. Escribí qué direcciones esperás en la caja. Después: `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh ver`. ¿La parte final sale de la MAC? ¿Hacia dónde apunta la ruta por defecto de IPv6?
3. En otra terminal, dejá una captura andando:

   ```sh
   sudo ip netns exec rd6-caja tcpdump -n -i eth0 icmp6
   ```

   En la primera, **escribí antes** qué mensajes van a aparecer hasta que salga el primer `ping`. Después vaciá la tabla de vecinos y mandá el `ping`, todo en una sola orden:

   ```sh
   sudo sh -c 'ip -n rd6-caja -6 neigh flush dev eth0; ip netns exec rd6-caja ping -c 3 -W 1 fe80::200:5eff:fe00:5301%eth0'
   ```

   Mirá en la captura lo que hay justo antes del primer `echo request`. **Como no se corrió, no podemos asegurarte cuál de estos dos casos vas a ver:**

   - **Aparece la pregunta:** un `neighbor solicitation` de la caja y un `neighbor advertisement` de `r1`. Anotá a qué dirección va la pregunta y compará su final con la que buscabas.
   - **No aparece:** la caja ya conocía la dirección física de `r1`. Buscá más arriba un mensaje que haya mandado `r1`, como un `neighbor solicitation`: pudo traerla. Los `router advertisement` de este laboratorio no la llevan. Anotá cuál fue y repetí la orden una vez.

   En los dos casos, `sudo ip -n rd6-caja -6 neigh` tiene que mostrar a `r1` con su MAC, `00:00:5e:00:53:01`. Van en una sola orden para que no llegue nada en el medio.
4. Predecí y probá otras tres: `2001:db8:20::30`, `192.168.20.30` y `fe80::200:5eff:fe00:5330%eth0`.
5. Corré `sudo bash laboratorio.sh sin-ipv4`. Predecí las cuatro direcciones de los puntos 3 y 4 y volvé a probarlas. Si una falla, anotá si aparece un error enseguida o hay que esperar.
6. Corré `sudo bash laboratorio.sh armar opaca` y `ver`. ¿Qué cambió en las direcciones de la caja? ¿Sus dos partes finales son iguales entre sí?
7. Si quedó una captura andando, cortala con Ctrl+C. Corré `sudo bash laboratorio.sh borrar`. Guardá otra vez `ip addr` e `ip -6 route` en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás? Los segundos que faltan para que venzan una dirección o una ruta (`valid_lft` y `expires`) cambian solos.

### Primera mitad, sin máquina virtual

1. Escribí, para cada destino, si va a haber respuesta desde la caja **con** IPv4 y **sin** IPv4, y por qué:
   - `fe80::200:5eff:fe00:5301%eth0`, la link-local de `r1` en el mostrador;
   - `fe80::200:5eff:fe00:5330%eth0`, la del plotter;
   - `192.168.20.30`;
   - `2001:db8:20::30`.
2. Comprobá los ocho resultados. El segundo comando quita antes IPv4 de todos los equipos:

   ```sh
   python3 red6.py probar redes/imprenta.txt caja 2001:db8:20::30
   python3 red6.py --sin-ipv4 probar redes/imprenta.txt caja 2001:db8:20::30
   ```

3. Mirá la `IDA` y la `VUELTA` por IPv6. ¿Con cuál de sus dos globales salió la caja? ¿Qué va a leer mañana quien mire el registro del plotter?
4. Probá la link-local de `r1` sin el `%eth0`. Si `r1` fuera el origen, ¿por qué haría falta todavía más?
5. En una copia, `cp redes/imprenta.txt redes/copia.txt`, borrá la línea `anuncia 2001:db8:10::/64`. Predecí qué direcciones le quedan a la caja y cuál de los cuatro destinos deja de andar sin IPv4. Comprobalo.
6. Escribí qué tres cosas de esta parte el programa no te puede mostrar.

### Segunda mitad, para las dos vías

Ahora son pedidos a un programa, por dirección o por nombre. Se corren con `pedir`, y con el puerto al final:

```sh
python3 red6.py --sin-ipv4 pedir redes/imprenta.txt caja plotter.imprenta.test 8080
```

1. Leé `redes/imprenta.txt` y completá esta tabla **antes** de correr nada. En la última columna va el primer motivo por el que falla.

   | Pedido desde la caja | Con IPv4 | Sin IPv4 | Si falla sin IPv4, por qué |
   | --- | --- | --- | --- |
   | `192.168.20.30`, puerto 8080 | | | |
   | `2001:db8:20::30`, puerto 9100 | | | |
   | `plotter.imprenta.test`, puerto 8080 | | | |
   | `trabajos.imprenta.test`, puerto 9100 | | | |

2. Comprobá los ocho.
3. En una copia nueva, hacé que `plotter.imprenta.test` ande sin IPv4 con **un** cambio. Escribilo antes: en qué equipo y qué línea.
4. Con esa misma copia, pedí `trabajos.imprenta.test`. Arreglalo de a un cambio por vez y anotá, después de cada uno, **cómo cambió el síntoma**. ¿Cuántos hicieron falta en total?

**Para retomar:** guardá las tablas y la lista de cambios con su síntoma.

## 5. La inmobiliaria (40 min, sin ayuda)

Caso ficticio. Una inmobiliaria tiene dos redes unidas por `r1`. En el frente están la computadora `recepcion` y el equipo `nombres`, que contesta los nombres. En el fondo está `contratos`, que guarda los contratos de alquiler y los muestra en el puerto 8080. El sábado, con el local cerrado, quitaron IPv4 para probar. Desde `recepcion`, `contratos.inmo.test` en el puerto 8080 queda esperando y no abre. Con IPv4 abría.

La red, antes de que alguien la tocara, está en `trabajo/inmobiliaria.txt`, que se creó con tu ronda. Si ya no tenés esa carpeta, corré otra vez `bash preparar.sh`. Quien lo revisó escribió este informe:

> 1. `contratos` muestra una dirección que empieza con `fe80:`, así que le llegó el anuncio de `r1`.
> 2. Desde `r1`, el `ping` a esa dirección con `%eth1` contesta. Entonces el programa de los contratos anda por IPv6.
> 3. En `recepcion`, el servidor de nombres figura solo como `192.168.90.53`. Sin IPv4 no puede averiguar ningún nombre: esa es la falla.
> 4. Además, en IPv6 no hay NAT: cuando `contratos` ande, los alquileres van a quedar abiertos a internet. Conviene volver a IPv4.

Leé el archivo, sin correr el programa todavía, y entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- el pedido de `recepcion` paso por paso, sin IPv4: el nombre, la ida, el programa y la vuelta;
- los cambios, en orden, para que ande sin IPv4, con el síntoma que esperás **después de cada uno**. Todavía hay computadoras que usan IPv4, así que por ahí tiene que seguir andando;
- para el punto 4, qué regla pedirías, en palabras, y cómo la comprobarías en una red propia;
- qué te haría cambiar de idea y qué no podés saber con ese archivo.

Recién entonces compará con `python3 red6.py --sin-ipv4 pedir trabajo/inmobiliaria.txt recepcion contratos.inmo.test 8080`. Hacé tus cambios de a uno en ese archivo y volvé a pedir después de cada uno. Cuando creas que está, corré `bash check.sh red`. Acepta cualquier reparación que ande por las dos versiones sin cambiar equipos, cables ni MAC. Si dice que todavía no anda, volvé a correr `pedir` antes de deshacer nada: como el nombre tiene dos direcciones, prueba primero la de IPv6 y después la de IPv4. Buscá dónde se corta la primera.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** los pasos de la parte 1, del [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html) y el [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html). Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [ip-link(8)](https://man7.org/linux/man-pages/man8/ip-link.8.html), [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) y [radvd.conf(5)](https://manpages.debian.org/trixie/radvd/radvd.conf.5.en.html). Todo eso solo se enlaza. Los casos, las redes y el programa son propios.
