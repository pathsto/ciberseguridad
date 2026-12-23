# Quién avisa y qué entra

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las páginas de manual (`man ping`, `man traceroute`) y las fuentes de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 175 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/05-icmp-ttl-y-mtu
python3 avisos.py
```

La última orden muestra las cuatro que vas a usar. `avisos.py` lee una red escrita en un archivo y aplica las reglas de la clase. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora.

**Elegí una vía** para la parte 4 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux, `sudo`, `iproute2`, `ping`, `tcpdump`, `nftables` y `tracepath`. Armás la red con network namespaces.
- **Sin máquina virtual:** la misma red en un archivo. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org. Si no podés usar Python, hacé a mano las partes 1, 2, 3 (pasos 1 a 3) y 5, y compará con la solución después de escribir todas tus predicciones. La ronda queda pendiente, y la parte 4 también si no tenés máquina virtual: anotalo.
- Si `avisos.py` nombra una línea del archivo, esa línea está mal escrita. Corregila o volvé a copiar el original.
- Si una página de la parte 1 no abre, hacé lo que puedas con las lecturas 1 y 3 y anotá qué quedó sin cotejar.
- Si `laboratorio.sh` se corta mientras arma, borra lo que había armado y termina. Corré `sudo bash laboratorio.sh borrar`, leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.

## 1. Los avisos en la fuente (25 min)

1. En [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html), en inglés, buscá «Destination Unreachable Message» y «Time Exceeded Message». Hacé una tabla con los códigos 0, 1, 3 y 4 del tipo 3 y el código 0 del tipo 11: qué dice cada uno y si lo manda un router (el texto dice *gateway*) o el equipo de destino.
2. ¿De dónde sale la dirección a la que va el aviso? ¿Qué parte del paquete original se copia, y para qué?
3. Fijate en el verbo: ¿el router **debe** mandar el aviso o **puede**? Compará con el comienzo del §5.2.7.1 de [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html) y con lo que dice su §5.3.1 del TTL agotado, y buscá en su §4.3.2.7 dos casos en los que está prohibido. ¿Qué te dice todo eso de un silencio?
4. Abrí `avisos.py`. En la función `viaje`, ¿en qué orden se fija el router en la ruta, el TTL, el tamaño y el vecino? En `avisar`, ¿en qué casos el equipo que mandó el paquete no se entera?

**Para retomar:** guardá la tabla y la lista de casos sin aviso.

## 2. Las cuentas de las cabeceras (25 min)

La red es la de la lectura: 1500 en todos los enlaces y 1400 entre `r1` y `r2`. Va de `recepcion` a `placas`. Todos los envíos son `ping`. En los de IPv6, suponé que el origen no parte: manda cada paquete entero.

1. **A mano**, completá la tabla: cuánto mide el paquete, si llega y, si no, quién lo nota.

   | | Versión | Datos | DF | Mide | ¿Llega? | Quién lo nota |
   | --- | --- | --- | --- | --- | --- | --- |
   | a | IPv4 | 1372 | sí | | | |
   | b | IPv4 | 1380 | sí | | | |
   | c | IPv4 | 1380 | no | | | |
   | d | IPv4 | 1472 | sí | | | |
   | e | IPv4 | 1473 | sí | | | |
   | f | IPv6 | 1352 | — | | | |
   | g | IPv6 | 1372 | — | | | |

2. Comprobá de a uno. Para IPv4 y para IPv6:

   ```sh
   python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1372
   python3 avisos.py mandar redes/clinica6.txt recepcion placas datos=1352
   ```

   Para mandar sin DF, agregá `df=no`. Si no coincide, buscá qué cabecera te faltó o te sobró.
3. Las filas `d` y `e` no llegan. ¿Es la misma falla? Compará quién lo dice.
4. Sin correr nada: por ese mismo enlace, ¿cuántos bytes de datos entran en un paquete de UDP por IPv4? ¿Y en uno de TCP por IPv4 sin opciones? ¿Y si esa cabecera TCP lleva 12 bytes de opciones? UDP mide 8 y TCP, 20 sin opciones.

**Para retomar:** guardá la tabla, con las cuentas que corregiste.

## 3. Cuatro fallas y una ronda (45 min)

1. En la misma red, predecí para cada envío de `recepcion` quién lo nota, qué dice el aviso y a quién va:

   | | Destino | Opciones |
   | --- | --- | --- |
   | a | `192.168.70.9` | |
   | b | `192.168.60.99` | |
   | c | `192.168.50.99` | |
   | d | `placas` | `ttl=1` |
   | e | `placas` | `ttl=2` |
   | f | `placas` | `ttl=3 datos=1400` |

   Comprobalos con `mandar`, por ejemplo:

   ```sh
   python3 avisos.py mandar redes/clinica.txt recepcion placas ttl=3 datos=1400
   ```

2. `redes/clinica-muda.txt` es la misma red, con un filtro en `r1`: ningún aviso sale de `r1` ni lo atraviesa. Predecí qué ve `recepcion` en cada uno de los seis. ¿Cuáles dejan de distinguirse? ¿Cuál sigue igual, y por qué? Comprobalo.
3. En `redes/clinica-bucle.txt`, alguien le puso a cada router una ruta por defecto hacia el otro. Predecí qué pasa con un `ping` a `192.168.70.9`, que sale con TTL 64: quién avisa y qué dice. Comprobalo, y después corré `python3 avisos.py trazar redes/clinica-bucle.txt recepcion 192.168.70.9`. ¿Cómo se reconoce el bucle?
4. **Una ronda nueva.** `bash preparar.sh` arma una red de tres routers y siete envíos al azar en `trabajo/`. Leé `trabajo/ronda.txt` y `trabajo/envios.txt` y completá `trabajo/respuestas.txt` a mano, mirando solo la ida del paquete. Cada respuesta es la palabra `llega` o tres datos: qué equipo lo nota, la falla y si `origen` se entera. En esa red, el router que dice `calla` no manda avisos propios, y sí deja pasar los de otros. Si lo nota el propio `origen`, se entera. Anotá cuántas esperás tener bien y corré `bash check.sh`. Si no tenés Bash, usá `python3 avisos.py preparar` y `python3 avisos.py comprobar`.

**Para retomar:** guardá tus predicciones y la ronda, con lo que corregiste. Para otra ronda, cambiale el nombre a `trabajo`.

## 4. La clínica en funcionamiento (45 min)

Los minutos no incluyen instalar paquetes.

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Cada equipo es un network namespace, y todo queda adentro de `rd5-recepcion`, `rd5-r1`, `rd5-r2` y `rd5-placas`.

1. En la máquina, afuera del laboratorio, guardá `ip route > antes.txt` e `ip -br link >> antes.txt`.
2. Armá la red y mirala: `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh ver`. Ubicá el enlace de 1400.
3. Abrí otra terminal y dejá una captura en `recepcion`: `sudo ip netns exec rd5-recepcion tcpdump -n -v -i eth0 icmp`. En la primera, predecí y mandá:

   ```sh
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.70.9
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.60.99
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.50.99
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 -t 2 192.168.60.30
   ```

   Para cada uno anotá el remitente del aviso, el texto y si el aviso aparece en la captura. ¿Cuál no aparece, y por qué?
4. Ahora el tamaño. Predecí y mandá con `-M do` y `-s 1372`, `-s 1373` y `-s 1473`:

   ```sh
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 -M do -s 1372 192.168.60.30
   ```

   Repetí el de 1373. ¿Quién lo dice la primera vez y quién la segunda? Mirá `sudo ip -n rd5-recepcion route get 192.168.60.30`. Después probá 1373 con `-M dont` y mirá la captura: ¿quién lo partió?
5. **El agujero negro.** Corré `sudo bash laboratorio.sh callar`: agrega en `rd5-r1` un filtro que descarta esos avisos. Borrá lo que `recepcion` recordaba con `sudo ip -n rd5-recepcion route flush cache`. Predecí el `ping` común y el de 1373 con DF, y comprobalos. Devolvé los avisos con `sudo bash laboratorio.sh hablar`.
6. Corré `sudo ip netns exec rd5-recepcion tracepath -n 192.168.60.30`. ¿En qué línea aparece el MTU de 1400? Compará los saltos con `python3 avisos.py trazar redes/clinica.txt recepcion placas`.
7. Cortá la captura con Ctrl+C y corré `sudo bash laboratorio.sh borrar`. Guardá otra vez `ip route` e `ip -br link` en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Copiá la red: `cp redes/clinica.txt redes/clinica-copia.txt`. En cada paso predecí, comprobá y volvé la copia a como estaba.
2. **Un segundo enlace angosto.** En la copia, agregá `mtu 1300` a la interfaz `192.168.60.1/24` de `r2` y a la de `placas`. Predecí quién avisa con `datos=1400` y quién con `datos=1300`, y qué número pone cada uno. ¿Cuántos avisos necesita `recepcion` para encontrar el MTU del camino?
3. **Un aviso sin camino de vuelta.** Borrá en `r2` la fila hacia `192.168.50.0/24`. Predecí qué ve `recepcion` con un `ping` a `192.168.60.99` y con uno a `placas`. ¿Quién se entera de que se perdió la respuesta de `placas`?
4. **El agujero negro.** Con `redes/clinica-muda.txt`, compará `datos=56` y `datos=1400`. Sacá de una copia solo la línea `calla` y repetí. ¿Llega ahora el paquete grande? ¿Qué cambió?
5. **Dos trazas.** Corré `trazar` de `recepcion` a `placas` con `clinica.txt` y con `clinica-placas-calla.txt`. Escribí qué podés afirmar de `placas` en cada una, y comprobá la segunda con `mandar`.
6. Escribí tres cosas que una captura real podría mostrar y este programa no puede.
7. Leé los pasos 3 a 6 de «Con máquina virtual», sin correrlos, y anotá qué opción de `ping` corresponde a `datos=`, a `df=si` y a `ttl=`.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado. Borrá `antes.txt`, `despues.txt` y la copia de la red si ya no los necesitás. Si cortaste `armar` con Ctrl+C, corré `sudo bash laboratorio.sh borrar`.

## 5. El informe del observatorio (35 min)

**Sin ayuda.** No abras `redes/observatorio.txt` ni corras `avisos.py` hasta terminar. Caso ficticio.

En un observatorio, la computadora de la `sala`, `172.22.1.15`, maneja la cámara de la `cupula`, `172.22.2.40`. Las órdenes que manda la sala llegan. Las fotos, que manda la cúpula, empiezan a transferirse y se quedan quietas, sin ningún error. Hay tres routers en fila. Este es el plano, con el MTU de cada interfaz:

| Equipo | Hacia la sala | Hacia la cúpula |
| --- | --- | --- |
| sala | — | `172.22.1.15`, 1500 |
| r1 | `172.22.1.1`, 1500 | `10.40.0.1`, 1420 |
| r2 | `10.40.0.2`, 1420 | `10.40.0.5`, 1500 |
| r3 | `10.40.0.6`, 1500 | `172.22.2.1`, 1500 |
| cupula | `172.22.2.40`, 1500 | — |

Estas pruebas las calculó `avisos.py`. Los `ping` son por IPv4 y con DF:

| Prueba | Resultado |
| --- | --- |
| `ping` de sala a cupula, 56 bytes de datos | Contesta |
| `ping` de cupula a sala, 56 bytes de datos | Contesta |
| `ping` de sala a cupula, 1400 bytes de datos | Aviso de `172.22.1.1`: no entra, MTU 1420 |
| `ping` de cupula a sala, 1400 bytes de datos | Nada |

Y una traza de `sala` a `cupula`:

```text
 1  172.22.1.1
 2  * * *
 3  10.40.0.6
 4  172.22.2.40
```

Quien lo revisó escribió este informe:

> 1. El `ping` contesta en los dos sentidos, así que hay rutas de ida y de vuelta entre la sala y la cúpula.
> 2. En la traza, el salto 2 no contesta: `r2` está caído.
> 3. El `ping` grande desde la sala recibió el aviso con el MTU, así que el tamaño ya quedó ajustado y las fotos van a entrar.
> 4. El `ping` grande desde la cúpula no dio ningún aviso. En ese sentido no hay un problema de tamaño: hay que cambiar la cámara.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- el recorrido de una foto en paquetes de 1500 con DF: qué equipo la descarta, qué aviso tendría que mandar, a quién y con qué número;
- cuántos bytes de datos lleva el `ping` con DF más grande que cruza, con la cuenta;
- un cambio que lo arregle, dónde va, y la prueba que harías después. Decí qué resultado esperás **antes** de volver a usar la cámara;
- qué haría que tires tu explicación a la basura;
- qué no podés saber con estos datos.

Recién entonces abrí `redes/observatorio.txt`, hacé tu cambio en una copia y comprobalo con `mandar`, de `cupula` a `sala`. Si sigue sin llegar, mirá quién descarta ahora antes de deshacerlo.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** los avisos de la parte 1, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) y [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). Las órdenes del laboratorio, de [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html), [tracepath(8)](https://man7.org/linux/man-pages/man8/tracepath.8.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html) y [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Todo eso solo se enlaza. Los casos, las tablas y el programa son propios.
