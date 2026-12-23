# Predecir a quién le llega cada trama

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, las páginas de manual (`man ip-neighbour`, `man bridge`, `man tcpdump`) y las fuentes de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 200 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/redes/labs/03-switch-y-arp
python3 red.py
```

La última orden muestra las cuatro que vas a usar. `red.py` lee una red escrita en un archivo y le aplica las reglas de la clase. **Calcula, no observa:** no abre conexiones ni mira la red de tu computadora.

**Elegí una vía** para la parte 4 y anotala. Las otras partes son iguales para las dos:

- **Con máquina virtual:** la tuya, con Linux, `sudo`, `iproute2`, `ping` y `tcpdump`. Armás la red con network namespaces.
- **Sin máquina virtual:** la misma red en un archivo, que se recorre con `red.py`. Junto a cada resultado anotá «calculado por un programa», no «observado».

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si `red.py` nombra una línea del archivo, esa línea está mal escrita. Corregila o volvé a copiar el original.
- Si falla una orden de `laboratorio.sh armar`, o lo cortás con Ctrl+C, borra lo que había armado y termina. Corré `sudo bash laboratorio.sh borrar`, leé el mensaje y, si no lo podés resolver, seguí por la vía sin máquina virtual.
- Si volvés a armar la red, cortá las capturas y empezalas de nuevo: las anteriores quedaron en los namespaces que se borraron.

## 1. Las reglas en la fuente (30 min)

1. En [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), en inglés, leé el §3.2.1, «Learning Bridges». *Bridge* es el switch. El último párrafo dice que la tabla no hace falta para que la red funcione bien. Explicá por qué con las reglas de la lectura 1, y qué empeora si la tabla está siempre vacía.
2. En el [§3.3.6](https://book.systemsapproach.org/internetworking/basic-ip.html), «Address Translation (ARP)», buscá qué hace un equipo que escucha una pregunta de ARP. Anotá los tres casos: ya tenía a quien pregunta, es el buscado, ninguna de las dos cosas.
3. Abrí `red.py`. En la función `trama`, buscá la línea que aprende y la que decide. ¿Qué pasaría si el switch aprendiera del **destino** en vez del origen? Seguilo a mano con dos tramas: `edicion` → `impresora` y después `notebook` → `impresora`. Respetá el orden de la lectura 1, primero aprende y después decide, y su regla chica. Después buscá en `recibir_arp` los tres casos del punto 2.

Si alguna página del libro no abre, hacé el punto con las lecturas 1 y 2 y anotá qué quedó sin cotejar.

**Para retomar:** guardá los tres casos y tu explicación del punto 3.

## 2. Diez tramas y un switch (35 min)

El estudio tiene ahora un switch de cinco puertos. `edicion` está en el 1, `impresora` en el 2 y `router` en el 4. Los puertos 3 y 5 van a un switch chico cada uno, en dos salas, siempre encendidos. `notebook` está en la sala del 3. La tabla empieza vacía y las entradas vencen a los 120 segundos sin tramas de ese equipo.

| | Suceso |
| --- | --- |
| 1 | `edicion` → `impresora` |
| 2 | `impresora` → `edicion` |
| 3 | `edicion` → `impresora` |
| 4 | `notebook` → broadcast |
| 5 | `router` → `notebook` |
| | Se llevan a `notebook` a la sala del puerto 5. No manda nada todavía |
| 6 | `edicion` → `notebook` |
| 7 | `notebook` → `router` |
| 8 | `edicion` → `notebook` |
| | Pasan 200 segundos sin tramas |
| 9 | `router` → `impresora` |
| 10 | `impresora` → `router` |

1. **A mano**, hacé una tabla con cinco columnas: trama, qué aprende el switch, qué encuentra cuando busca el destino, por qué puertos sale y si le llega al destino. Los puertos de los switches chicos cuentan aunque no tengan a nadie.
2. Compará, de a una:

   ```sh
   python3 red.py seguir redes/tramas.txt
   ```

   En el archivo, `todos` es el broadcast. Si no coincide, buscá en qué paso estuvo la diferencia: al aprender o al decidir.
3. Sin correr nada, contestá:
   - si la trama 2 no hubiera existido, ¿cuáles cambian?
   - si alguien hubiera vaciado la tabla del switch justo antes de la 6, ¿por dónde salía la 6, y llegaba?

   Comprobalo con una copia del archivo, por ejemplo `redes/tramas-copia.txt`. Vaciar la tabla se escribe `vaciar switch`.
4. **Una ronda nueva.** `bash preparar.sh` arma ocho tramas al azar en `trabajo/`. Leé `trabajo/ronda.txt` y completá `trabajo/respuestas.txt` a mano, con los puertos por los que sale cada una, en cualquier orden, como `1 2 5`. Anotá cuántas esperás tener bien y corré `bash check.sh`. Si no tenés Bash, usá `python3 red.py preparar` y `python3 red.py comprobar`.

**Para retomar:** guardá la tabla y tu ronda, con las respuestas que corregiste. Para otra ronda, cambiale el nombre a `trabajo`.

## 3. Antes del paquete, una pregunta (40 min)

La misma red, con IP. Todas las tablas están vacías: la del switch y la de vecinos de cada equipo. `notebook` volvió al puerto 3.

| Equipo | Puerto | IP | Default gateway |
| --- | --- | --- | --- |
| `edicion` | 1 | `192.168.30.20/24` | `192.168.30.1` |
| `impresora` | 2 | `192.168.30.30/24` | `192.168.30.1` |
| `notebook` | 3 | `192.168.30.40/24` | `192.168.30.1` |
| `router` | 4 | `192.168.30.1/24` | |

Pasan cuatro cosas, una atrás de otra. Nada llega a vencer:

- **a.** `edicion` le manda un pedido a `192.168.30.30`, que contesta.
- **b.** `edicion` le manda un pedido a `198.51.100.7`, que está en otra red y contesta.
- **c.** `notebook` le manda un pedido a `192.168.30.20`, que contesta.
- **d.** `edicion` le manda un pedido a `192.168.30.99`. Nadie tiene esa IP.

1. **A mano**, escribí todas las tramas en orden. Para cada una: quién la manda, a qué dirección Ethernet va, si lleva ARP o un paquete IP, qué IP de destino tiene ese paquete y por qué puertos sale. Decidí vos cuántas son. Contá una sola pregunta de ARP cuando nadie contesta.
2. Escribí cómo quedan al final la tabla del switch y las cuatro tablas de vecinos.
3. Comprobá con `python3 red.py seguir redes/arp.txt`. Si te sobró o te faltó una trama, buscá qué tabla leíste mal.
4. Predecí qué ve alguien que captura en `notebook` durante a, b, c y d. Comprobalo con `python3 red.py capturar redes/arp.txt notebook`.
5. En **c**, ¿por qué `notebook` tuvo que preguntar, si ya había escuchado las preguntas de `edicion`?
6. Mirando solo la captura del punto 4, ¿qué diferencia hay entre la pregunta por `192.168.30.30`, que sí tuvo respuesta, y la pregunta por `192.168.30.99`, que no la tuvo?

**Para retomar:** guardá la lista de tramas y las cinco tablas.

## 4. Borrar una tabla y no la otra (60 min)

Los mismos cuatro equipos, ahora en un switch de cuatro puertos: `edicion` en el 1, `impresora` en el 2, `notebook` en el 3 y `router` en el 4.

### Con máquina virtual

**Este laboratorio todavía no se corrió.** El script y las órdenes se escribieron con la documentación. No hay una salida de referencia: vale lo que veas en tu máquina. Leé `laboratorio.sh` antes de darle `sudo`. Cada equipo es un network namespace, una copia aparte de la red adentro de la misma máquina. El switch es otro, con un *bridge* de Linux. Cada cable es un par de interfaces virtuales (`veth`). Las cuatro direcciones Ethernet son las de la lectura 1.

1. En la máquina, afuera del laboratorio, guardá `ip route > antes.txt` e `ip -br link >> antes.txt`.
2. Armá la red y mirá las tablas: `sudo bash laboratorio.sh armar` y `sudo bash laboratorio.sh ver`. ¿Qué esperás que haya aprendido el switch antes de que nadie hable?
3. Abrí dos terminales más y dejá una captura en cada una. `-e` muestra las direcciones Ethernet:

   ```sh
   sudo ip netns exec rd3-notebook tcpdump -e -n -i eth0
   sudo ip netns exec rd3-impresora tcpdump -e -n -i eth0
   ```

   **Predecí** qué va a mostrar cada una. Después, en la primera terminal:

   ```sh
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   sudo bash laboratorio.sh ver
   ```

   Si unos segundos más tarde aparece una pregunta de ARP dirigida a un solo equipo, es la confirmación que cuenta la lectura 3.
4. **Que olvide el switch.** Predecí qué va a ver `notebook`. Corré las dos órdenes seguidas:

   ```sh
   sudo bridge -n rd3-switch fdb flush dev br0 dynamic
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   ```

   Si tu `bridge` no conoce `flush`, vaciá el puerto de la impresora con `sudo ip -n rd3-switch link set dev p2 type bridge_slave fdb_flush`.

   Si `notebook` no ve el paquete, alguien habló entre las dos órdenes y el switch volvió a aprender: repetilas en una sola línea, unidas con `&&`. Si ve una pregunta de ARP en broadcast, `edicion` tampoco tenía la entrada: mirá `ver` antes de seguir.
5. **Que olvide el equipo.** Predecí y corré:

   ```sh
   sudo ip -n rd3-edicion neigh flush dev eth0
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   ```

   Si `notebook` no ve ninguna pregunta, `edicion` volvió a aprender a la impresora: repetí las dos órdenes en una sola línea. Después compará lo que vio en los puntos 4 y 5. Mirando solo esa captura, ¿qué sabés en cada caso de la tabla del switch y qué de la de `edicion`?
6. **Hacia otra red.** Cortá la captura de `impresora` y empezá una igual en `rd3-router`. `198.51.100.7` hace de equipo de otra red: para no armar otra, esa IP está puesta en el propio router. Predecí la dirección Ethernet y la IP de destino del pedido, y corré el `ping` desde `rd3-edicion` a `198.51.100.7`.
7. **Un ausente.** Predecí cuántas preguntas va a ver `notebook` y corré el `ping` a `192.168.30.99`. Enseguida mirá `sudo ip -n rd3-edicion neigh show`. ¿En qué estado está esa entrada?
8. Cortá las capturas con Ctrl+C y corré `sudo bash laboratorio.sh borrar`. Guardá otra vez `ip route` e `ip -br link` en `despues.txt` y compará con `diff antes.txt despues.txt`. ¿Qué esperás?

### Sin máquina virtual

1. Copiá la red: `cp redes/tablas.txt redes/tablas-copia.txt`. Leela. Ya trae un pedido de `edicion` a la impresora. **Predecí** las tramas y cuáles ve `notebook`. Comprobalo con `seguir` y con `capturar`.
2. **Que olvide el switch.** Agregá al final `vaciar switch` y `pedir edicion 192.168.30.30`. Predecí qué ve `notebook` en el segundo pedido y comprobá.
3. **Que olvide el equipo.** Cambiá `vaciar switch` por `vaciar edicion`, que borra su tabla de vecinos. Predecí y comprobá. Mirando solo la captura de `notebook`, ¿qué sabés en cada caso de la tabla del switch y qué de la de `edicion`?
4. **Que pase el tiempo.** Cambiá esa línea por `esperar 200` y después por `esperar 1000`. En el archivo están los dos plazos. ¿Qué tabla vence en cada caso, y a cuál de los puntos anteriores se parece?
5. **Hacia otra red.** Agregá `pedir edicion 198.51.100.7`. Predecí las dos direcciones de destino del pedido.
6. **Un ausente.** Volvé a copiar el original. Agregá `pedir edicion 192.168.30.99` y mirá la captura de `notebook`. En otra copia, agregá `apagar impresora`, `vaciar edicion` y `pedir edicion 192.168.30.30`. ¿Se distinguen, para `edicion`, una IP que nadie usa y un equipo apagado?
7. Escribí tres cosas que una captura real podría mostrar y este programa no puede.
8. Leé los puntos 3 a 7 de «Con máquina virtual», sin correrlos, y anotá qué orden de Linux corresponde a cada cambio que hiciste en la copia.

**Para retomar:** guardá cada predicción con su resultado, y si fue observado o calculado.

## 5. El informe de la óptica (35 min)

**Sin ayuda**, sin correr `red.py` y sin abrir `redes/optica.txt` hasta el final. Caso ficticio.

Una óptica tiene cuatro equipos en un switch de cuatro puertos:

| Equipo | IP |
| --- | --- |
| `mostrador` | `10.60.5.20` |
| `taller`, la máquina que talla lentes | `10.60.5.30` |
| `respaldo` | `10.60.5.40` |
| `router` | `10.60.5.1` |

El plano dice que la red es `10.60.5.0/24`. El servidor de recetas, `10.80.1.7`, está en otro local, detrás del router. Desde hoy, `mostrador` no puede abrir las recetas. El taller recibe sus trabajos.

Alguien capturó en `respaldo` desde las 10:00. **Esta captura la armó `red.py`**, con el tiempo en segundos desde esa hora. `->` separa quién manda la trama y a quién va:

```text
   0 s  mostrador -> todos  ARP: ¿quién tiene 10.60.5.30? Contestale a 10.60.5.20
 420 s  mostrador -> taller  IP: de 10.60.5.20 a 10.60.5.30
 430 s  mostrador -> todos  ARP: ¿quién tiene 10.80.1.7? Contestale a 10.60.5.20
 440 s  respaldo -> todos  ARP: ¿quién tiene 10.60.5.1? Contestale a 10.60.5.40
 440 s  router -> respaldo  ARP: 10.60.5.1 soy yo, router
 440 s  respaldo -> router  IP: de 10.60.5.40 a 10.80.1.7
 440 s  router -> respaldo  IP: de 10.80.1.7 a 10.60.5.40
```

Con eso escribió este informe:

> 1. A las 10:00 `mostrador` preguntó por el taller y no hubo respuesta. El taller todavía estaba apagado.
> 2. A las 10:07 nos llegó una trama que era para el taller. El switch está fallando: hay que cambiarlo.
> 3. Diez segundos después, `mostrador` preguntó por el servidor de recetas y nadie contestó. El servidor estaba apagado.
> 4. A los 440 segundos el servidor le contestó a `respaldo`. Se ve que lo encendieron en el medio. No hay nada que arreglar.

Entregá:

- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- qué línea de la captura muestra la falla, y por qué esa línea no tendría que existir;
- qué revisarías en `mostrador`, qué valor esperás encontrar y qué cambiarías;
- qué tramas esperás ver desde `respaldo` después del arreglo, cuando `mostrador` vuelva a pedir las recetas;
- qué haría que tires tu explicación a la basura;
- qué no podés saber con esta captura.

Recién entonces abrí `redes/optica.txt` y corré `python3 red.py seguir redes/optica.txt`. Hacé tu cambio en una copia y volvé a correrlo. Si no coincide con lo que esperabas, buscá qué tabla o qué decisión leíste mal antes de tocar otra cosa.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las reglas de la parte 1, de los §§3.2.1 y 3.3.6 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), de Larry Peterson y Bruce Davie. Las órdenes del laboratorio, de [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-link(8)](https://man7.org/linux/man-pages/man8/ip-link.8.html), [bridge(8)](https://man7.org/linux/man-pages/man8/bridge.8.html), [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) y [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Todo eso solo se enlaza. Los casos, las tablas y el programa son propios.
