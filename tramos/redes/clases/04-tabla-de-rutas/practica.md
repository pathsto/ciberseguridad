# Predecir la ida y la vuelta

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las páginas de manual (`man ip-route`, `man tcpdump`) y la fuente de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 175 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/04-tabla-de-rutas
python3 rutas.py
```

La última orden muestra las cuatro que vas a usar. `rutas.py` lee tablas escritas en archivos y les aplica la regla. No abre conexiones ni mira la red de tu computadora.

**Elegí una vía** para la parte 4 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux, `sudo`, `iproute2`, `ping` y `tcpdump`. Armás la red de verdad, con network namespaces.
- **Sin máquina virtual:** la misma red en un archivo, que se recorre con `rutas.py`. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `rutas.py` nombra una línea del archivo, esa línea está mal escrita. Corregila o volvé a copiar el original. `has host bits set` quiere decir que la dirección no es la primera de su red: va `10.0.0.0/30`, no `10.0.0.1/30`.
- Si `laboratorio.sh` se corta, borra lo que había armado y termina. Corré `sudo bash laboratorio.sh borrar`, leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.
- Si volvés a armar la red, cortá la captura y empezala de nuevo: la anterior quedó en el namespace que se borró y no va a mostrar nada.

## 1. La regla en la fuente (20 min)

1. En [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), en inglés, buscá el final del §3.3.5, «IP Forwarding Revisited». Anotá con tus palabras la regla y qué fila usan los dos destinos del ejemplo del libro.
2. Más arriba, en el mismo §3.3.5, debajo de la tabla 12, el libro describe el envío con un bucle: recorre las filas y entrega el paquete cuando una coincide. Escribí qué fila usaría ese bucle para `171.69.10.5` si la tabla tuviera primero la fila de 16 bits y después la de 24. ¿Coincide con la regla del final? ¿Qué le cambiarías al bucle? Si la página del libro no abre, hacé el punto 3 con la lectura 1 y anotá que los puntos 1 y 2 quedaron sin cotejar.
3. Abrí `rutas.py` y buscá la función `elegir`. ¿Qué parte marca y qué parte elige? ¿Qué devuelve si no marcó ninguna?

**Para retomar:** guardá la regla con tus palabras y el bucle corregido.

## 2. Elegir la fila (35 min)

Esta es la tabla del router `central`. Está también en `redes/central.txt`.

| Destino | Siguiente salto |
| --- | --- |
| `172.16.0.0/24` | conectada |
| `10.20.0.0/30` | conectada |
| `10.20.0.4/30` | conectada |
| `0.0.0.0/0` | `172.16.0.254` |
| `172.16.0.0/16` | `10.20.0.2` |
| `172.16.40.0/22` | `10.20.0.6` |
| `172.16.42.0/24` | `10.20.0.2` |
| `172.16.42.64/26` | `172.16.0.9` |

Un `/22` deja libres los últimos 2 bits del tercer número: junta cuatro valores seguidos, acá de 40 a 43. Un `/26` parte el último número en cuatro bloques de 64. Un `/30` tiene cuatro direcciones.

1. **A mano**, hacé una tabla con cuatro columnas: destino, filas que lo incluyen, fila que se usa y siguiente salto. Completala para estos ocho: `172.16.0.77`, `172.16.41.5`, `172.16.42.10`, `172.16.42.100`, `172.16.42.130`, `172.16.44.1`, `172.17.0.1` y `10.20.0.6`.
2. Compará, de a uno:

   ```sh
   python3 rutas.py elegir redes/central.txt central 172.16.0.77
   ```

   Si no coincide, buscá en qué paso estuvo la diferencia: al marcar o al elegir.
3. Sin correr nada, contestá qué cambia para los ocho destinos si se borra la fila `172.16.42.0/24`, y qué cambia si se borra la ruta por defecto. Comprobalo con una copia del archivo, por ejemplo `redes/central-copia.txt`.
4. **Una ronda nueva.** `bash preparar.sh` arma una tabla y seis destinos al azar en `trabajo/`. Leé `trabajo/ronda.txt` y completá `trabajo/respuestas.txt` a mano, con el prefijo completo de la fila, como `172.16.0.0/16`, o la palabra `ninguna`. Las filas de las redes conectadas no están escritas: salen de cada `interfaz`. Anotá cuántas esperás tener bien y corré `bash check.sh`. Si no tenés Bash, usá `python3 rutas.py preparar` y `python3 rutas.py comprobar`.

**Para retomar:** guardá las dos tablas y tu ronda, con las respuestas que corregiste. Para otra ronda, cambiale el nombre a `trabajo`.

## 3. Tres silencios iguales (35 min)

La imprenta tiene cuatro equipos en fila: caja, `r1`, `r2` y plotter. En las tres variantes de abajo pasa lo mismo: el `ping` de la caja al plotter no tiene respuesta. Suponé que ningún aviso de error llega a la caja.

Las interfaces son siempre estas: caja `192.168.10.20/24`; `r1` `192.168.10.1/24` y `10.0.0.1/30`; `r2` `10.0.0.2/30` y `192.168.20.1/24`; plotter `192.168.20.30/24`. Los dos routers reenvían. Estas son las filas que **no** son de redes conectadas:

| Equipo | Variante A | Variante B | Variante C |
| --- | --- | --- | --- |
| caja | `/0` por `192.168.10.1` | `/0` por `192.168.10.1` | `/0` por `192.168.10.1` |
| r1 | `192.168.20.0/24` por `10.0.0.2` | ninguna | `192.168.20.0/24` por `10.0.0.2` |
| r2 | ninguna | `192.168.10.0/24` por `10.0.0.1` | `192.168.10.0/24` por `10.0.0.1` |
| plotter | `/0` por `192.168.20.1` | `/0` por `192.168.20.1` | `/0` por `192.168.20.254` |

`/0` es la ruta por defecto, `0.0.0.0/0`. Ningún equipo tiene la dirección `192.168.20.254`.

1. Para cada variante, escribí la ida y la vuelta equipo por equipo: qué destino busca, qué fila usa y a quién le da el paquete. Marcá dónde se corta.
2. Para cada variante, predecí qué mostraría una captura en la interfaz del plotter: ¿entra el pedido?, ¿intenta salir la respuesta?
3. Comprobá los recorridos:

   ```sh
   python3 rutas.py recorrer redes/imprenta-a.txt caja plotter
   ```

   y lo mismo con `imprenta-b.txt` e `imprenta-c.txt`. Si la ida no llega, el programa no recorre la vuelta: no hay respuesta que mandar. Para comprobar tu predicción de esa vuelta, recorré desde el otro extremo, de `plotter` a `caja`, y mirá solo la `IDA`.
4. Escribí la reparación más chica de cada una: en qué equipo, qué fila y por qué. Hacela en una copia del archivo y volvé a recorrer. Una línea nueva se escribe como las que ya están: `ruta 192.168.10.0/24 via 10.0.0.1`.
5. Si solo sabés que el pedido entra en el plotter, ¿qué variantes siguen siendo posibles? ¿Qué más hay que mirar en esa captura para separarlas?

**Para retomar:** guardá los seis recorridos y las tres reparaciones.

## 4. Una respuesta que no vuelve (45 min)

La red es más chica: `caja` (`192.168.10.20`), un solo router `r1` (`192.168.10.1` y `192.168.20.1`) y `plotter` (`192.168.20.30`). Algo falta.

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Cada equipo es un network namespace, y cada cable, un par de interfaces virtuales (`veth`). Todo queda adentro de `rd4-caja`, `rd4-r1` y `rd4-plotter`.

1. En la máquina, afuera del laboratorio, guardá `ip route > antes.txt` e `ip -br link >> antes.txt`.
2. Armá la red y mirala: `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh ver`. Escribí las tres tablas. **Predecí** la ida y la vuelta, y qué se va a ver en el plotter.
3. Abrí otra terminal y dejá la captura andando:

   ```sh
   sudo ip netns exec rd4-plotter tcpdump -n -i eth0 icmp
   ```

   En la primera, primero al router y después al plotter:

   ```sh
   sudo ip netns exec rd4-caja ping -c 3 -W 1 192.168.10.1
   sudo ip netns exec rd4-caja ping -c 3 -W 1 192.168.20.30
   ```

   Compará. ¿Qué viaje falla? ¿Qué línea de la captura lo muestra?
4. Agregá la fila que falta y repetí el `ping`, con la captura todavía andando. Antes, escribí la orden y en qué equipo va. Tiene esta forma: `sudo ip -n <namespace> route add default via <router>`.
5. **Ahora rompé la ida.** Corré `sudo ip -n rd4-caja route del default`. Predecí qué ve la caja y qué ve la captura, y hacé el `ping`. ¿Es el mismo síntoma que en el punto 3? Devolvé la fila.
6. **Y ahora el reenvío.** Corré `sudo ip netns exec rd4-r1 sysctl -w net.ipv4.ip_forward=0`. Predecí el `ping` de la caja a `192.168.10.1` y a `192.168.20.30`. Comprobá los dos y devolvé el 1.
7. **El prefijo más largo, preguntado al kernel.** Agregá una fila hacia un router que no existe: `sudo ip -n rd4-caja route add 192.168.20.128/25 via 192.168.10.2`. Predecí la fila para `192.168.20.30` y para `192.168.20.200`, y comprobalo con `sudo ip -n rd4-caja route get` y cada dirección.
8. Cortá la captura con Ctrl+C y corré `sudo bash laboratorio.sh borrar`. Guardá otra vez `ip route` e `ip -br link` en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Copiá la red: `cp redes/taller.txt redes/taller-copia.txt`. Leela y escribí las tres tablas, con las filas de las redes conectadas. **Predecí** la ida y la vuelta.
2. Corré `python3 rutas.py recorrer redes/taller-copia.txt caja plotter` y compará. ¿Qué viaje falla?
3. Agregá en la copia la fila que falta, en el equipo que corresponde, y repetí.
4. **Ahora rompé la ida.** Borrá la ruta de la caja, predecí y recorré. En una computadora real, ¿la caja esperaría en silencio o tendría un error enseguida? Buscalo en la lectura 1. Devolvé la fila.
5. **Y ahora el reenvío.** Cambiá la palabra `router` por `equipo` delante de `r1`: así el programa lo trata como un equipo que no reenvía. Predecí el recorrido hacia el plotter y hacia `r1` (`recorrer redes/taller-copia.txt caja r1`). Devolvé la palabra.
6. **El prefijo más largo.** Agregale a la caja `ruta 192.168.20.128/25 via 192.168.10.2`. Predecí la fila para `192.168.20.30` y para `192.168.20.200`, y comprobalo con `elegir`.
7. Escribí tres cosas que una captura real podría mostrar y este programa no puede.
8. Leé los puntos 4 a 7 de «Con máquina virtual», sin correrlos, y anotá qué orden de Linux corresponde a cada cambio que hiciste en la copia.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado.

## 5. El informe del vivero (40 min)

**Sin ayuda** y sin correr `rutas.py` hasta el final. Caso ficticio.

Un vivero tiene dos locales. En el primero, `172.20.1.0/24`, está la computadora del mostrador, `172.20.1.15`. En el segundo, `172.20.2.0/24`, están el controlador de riego, `172.20.2.40`, y una cámara, `172.20.2.200`. Hace un mes cambiaron el enlace entre los locales: ahora lo unen `r1` y `r2`. Los dos routers viejos se retiraron. Estas son las tablas completas, antes de que alguien las tocara:

| Equipo | Destino | Siguiente salto |
| --- | --- | --- |
| mostrador | `172.20.1.0/24` | conectada |
| mostrador | `0.0.0.0/0` | `172.20.1.1` (r1) |
| r1 | `172.20.1.0/24` | conectada |
| r1 | `10.30.0.0/30` | conectada |
| r1 | `172.20.2.0/24` | `10.30.0.2` (r2) |
| r1 | `172.20.2.128/25` | `172.20.1.9` |
| r2 | `10.30.0.0/30` | conectada |
| r2 | `172.20.2.0/24` | conectada |
| r2 | `0.0.0.0/0` | `10.30.0.1` (r1) |
| riego | `172.20.2.0/24` | conectada |
| riego | `0.0.0.0/0` | `172.20.2.1` (r2) |
| cámara | `172.20.2.0/24` | conectada |
| cámara | `0.0.0.0/0` | `172.20.2.9` |

Los dos routers reenvían. Desde el mostrador, el `ping` al riego contesta y el `ping` a la cámara no. Quien lo revisó escribió este informe:

> 1. El riego contesta, así que `r1`, `r2` y el enlace andan.
> 2. El riego y la cámara están en la misma red, `172.20.2.0/24`. Si uno contesta, el camino sirve para los dos.
> 3. Entonces la cámara está apagada. Hay que ir a encenderla.
> 4. Por las dudas, agregué en el mostrador la fila `172.20.2.0/24` por `172.20.1.1`. Sigue sin andar: eso confirma lo anterior.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- la ida y la vuelta entre el mostrador y la cámara, equipo por equipo;
- los cambios, en orden, para que ande, con la observación que harías **después de cada uno** y qué esperás ver en el mostrador y en la interfaz de la cámara;
- qué haría que tires tu explicación a la basura;
- qué no podés saber con estas tablas.

Recién entonces compará con `python3 rutas.py recorrer redes/vivero.txt mostrador camara`. Hacé tus cambios en una copia, de a uno, y volvé a recorrer después de cada uno. Si después de un cambio sigue sin llegar, mirá en qué viaje se corta ahora antes de deshacerlo. Si cambiás dos cosas juntas y anda, no sabés cuál hacía falta.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la regla y el bucle de la parte 1, de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html) y la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). Todo eso solo se enlaza. Los casos, las tablas y el programa son propios.
