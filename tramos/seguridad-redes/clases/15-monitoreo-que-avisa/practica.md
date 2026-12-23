# Tu sensor, y una red con tres fallas

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con máquina virtual:** una propia, con Debian 13, como la del tramo Redes de datos. Hace falta `sudo` para instalar y para armar la red de prueba.
- **Sin máquina virtual:** en Linux, macOS o WSL (el Linux que se instala dentro de Windows), con Bash y Python 3.9 o posterior. En las partes 2 y 3 usás las capturas guardadas. Junto a esos resultados anotá «leído», no «ejecutado».

Sin ninguna de las dos, podés hacer todo en papel con las salidas del final. Para la parte 5, usá la ronda 5, que está ahí.

La red de prueba vive dentro de tu máquina virtual, en *network namespaces*: redes separadas en un mismo equipo. No se captura ninguna otra red. Los demás datos son inventados.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Preparar, y qué cuenta el kernel (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/15-monitoreo-que-avisa
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. **Solo con máquina virtual.** Instalá lo que falte. Debian deja a Suricata encendido y mirando la red: acá no hace falta, así que se apaga enseguida.

   ```sh
   sudo apt update
   sudo apt install suricata tcpdump nftables curl
   sudo systemctl disable --now suricata
   systemctl is-active suricata
   ```

   El último tiene que decir `inactive` o `failed`. Si dice `active`, no sigas.
3. Leé en inglés dos partes cortas de la documentación de Suricata 7.0.10: [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), §§11.6.1.1 y 11.6.2, y [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html), §11.11.2. *Userspace* es donde corren los programas, afuera del kernel. *AF_PACKET* es una de las maneras de capturar en Linux. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué paquetes cuenta `kernel_drops`?
   - ¿Por qué dice que ese número no suele ser toda la historia?
   - ¿Debajo de qué porcentaje recomienda estar, y qué se pierde si es mucho más alto?
   - `tcp.reassembly_gap` cuenta los huecos en una conexión TCP. ¿Qué otras dos cosas, además de los paquetes perdidos, lo hacen subir? Anotalas: una vuelve en la parte 3.
4. Hacé la cuenta. Un sensor inventado muestra `capture.kernel_packets` 52.000 y `capture.kernel_drops` 1.300. ¿Qué porcentaje es? Buscás un pedido en sus registros y no está: ¿qué escribís?

**Para retomar:** guardá las cuatro respuestas y la cuenta.

## 2. Tu sensor, de punta a punta (45 min)

Esta es la red de prueba. Los tres equipos y el router `r1` son *namespaces* de tu máquina:

```text
 taller  10.15.1.10 ----- taller0 +----+
                                  | r1 | serv0 ----- servidor 10.15.2.10, puertos 80 y 8080
 agente  10.15.3.10 ----- agente0 +----+
```

`r1` filtra. `taller` puede usar los dos puertos; `agente`, donde trabaja un agente de IA, solo el 80. Nadie de `agente` debería pedir `/sueldos`: el filtro no lo impide, porque ve el puerto y no la página. De eso avisa una regla.

1. Leé los dos archivos que vas a usar:

   ```text
   alert http 10.15.0.0/16 any -> 10.15.2.10 any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba-del-sensor"; startswith; sid:1001500; rev:1;)
   alert http 10.15.3.0/24 any -> 10.15.2.10 any (msg:"El agente pide los sueldos"; flow:established,to_server; http.uri; content:"/sueldos"; startswith; sid:1001501; rev:1;)
   ```

   Son las reglas de Suricata, `propia/vigilancia.rules`. `sid` es el número de cada una. Y esta es la configuración del script de avisos, `propia/avisar.txt`:

   ```text
   prueba 1001500             # la regla que reconoce el evento de prueba
   alerta 1001501             # las reglas que pasan a los avisos
   zona taller 10.15.1.10     # desde dónde tiene que llegar una prueba en cada ronda
   zona agente 10.15.3.10
   ```

2. **Predecí.** En la ronda 1 se hacen tres pedidos al puerto 80: la prueba desde `taller`, la prueba desde `agente` y `/sueldos` desde `agente`. El sensor está en `serv0`. ¿Cuántas alertas va a guardar Suricata? ¿Qué renglones va a escribir el script?
3. **Armá la red** y probá los accesos. Leé `red.sh` antes de darle `sudo`: toca solo los *namespaces* que empiezan con `sr15-`.

   ```sh
   sudo bash red.sh armar
   sudo bash red.sh probar
   ```

   Los cuatro renglones tienen que empezar con `bien`: tres accesos que pasan y uno que no.
4. **El sensor.** En esta terminal, empezá a capturar en la interfaz elegida:

   ```sh
   sudo ip netns exec sr15-r1 tcpdump -i serv0 -U -Z "$USER" -w trabajo/r1.pcap
   ```

   | Parte | Qué hace |
   | --- | --- |
   | `ip netns exec sr15-r1` | Corre lo que sigue adentro del router de prueba |
   | `-i serv0` | Mira esa interfaz y ninguna otra |
   | `-U` | Escribe cada paquete apenas llega |
   | `-Z "$USER"` | Una vez abierta la interfaz, sigue con tu usuario: el archivo queda a tu nombre |
   | `-w` | Guarda la captura en ese archivo |

5. **Los pedidos.** Abrí otra terminal en la misma carpeta. `curl` hace un pedido HTTP y muestra la respuesta:

   ```sh
   sudo ip netns exec sr15-taller curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
   sudo ip netns exec sr15-agente curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
   sudo ip netns exec sr15-agente curl "http://10.15.2.10/sueldos"
   ```

   Cada uno contesta `Datos inventados.`. Volvé a la primera terminal y cortá con Ctrl-C. ¿Cuántos paquetes capturó y cuántos descartó el kernel?
6. **Regla y registro.** Suricata lee el archivo:

   ```sh
   mkdir trabajo/s1
   suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -k none -l trabajo/s1
   python3 leer.py eve trabajo/s1/eve.json
   ```

   `-r` lee una captura, `-S` usa solo esas reglas y `-l` elige la carpeta. `-k none` le pide que no revise la suma de control de los paquetes; en la parte 3 vas a ver por qué. Un mensaje sobre un «unix command socket» es normal.
7. **El aviso.** El script recibe la configuración, el número de ronda, la captura, el registro y el archivo donde agrega los avisos:

   ```sh
   python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
   ```

   Compará con tu predicción.
8. **Seguí un solo pedido**, la prueba de `agente`, por los cinco pasos. Hacé una tabla con el paso, el archivo o la pantalla donde lo encontraste y la hora:

   ```sh
   cat trabajo/servidor.txt
   python3 leer.py captura trabajo/r1.pcap
   python3 leer.py eve trabajo/s1/eve.json
   cat trabajo/avisos.txt
   ```

   En `servidor.txt`, los renglones con `/acceso` son de `red.sh probar`.
9. Abrí `avisar.py`. ¿En qué renglón arma la marca de la ronda? ¿Qué hace si una alerta tiene un número que no está en la configuración?

Sin máquina virtual: hacé los puntos 1, 2, 8 y 9 con `propia/guardado/`, que tiene `servidor.txt`, `r1.pcap`, `r1.txt` (lo que mostró `tcpdump`) y `s1.jsonl` (el `eve.json`). El punto 7 queda así:

```sh
python3 avisar.py propia/avisar.txt 1 propia/guardado/r1.pcap propia/guardado/s1.jsonl trabajo/avisos.txt
```

Sin computadora: **salidas A**.

**Para retomar:** guardá la tabla de los cinco pasos. Si apagás la máquina virtual, la red desaparece: se vuelve a armar con `sudo bash red.sh armar`.

## 3. Cuatro maneras de dejar de mirar (25 min)

Desde acá, `red.sh ronda` hace los tres pedidos y, si le das una interfaz, también captura.

Para cada ronda, **antes** de correr el script, escribí qué renglones van a salir.

1. **El sensor apagado.** Nadie captura, y los pedidos se hacen igual:

   ```sh
   sudo bash red.sh ronda 2 apagado
   python3 avisar.py propia/avisar.txt 2 trabajo/r2.pcap trabajo/s2/eve.json trabajo/avisos.txt
   ```

   Esos dos archivos no existen: es lo que se encuentra un script cuando el sensor no corrió. ¿Se enteró alguien?
2. **Los archivos de antes.** El script lee los de la ronda 1 y busca la marca de la 2:

   ```sh
   python3 avisar.py propia/avisar.txt 2 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
   ```

   ¿Qué habría dicho un script que solo busca «una alerta de prueba»? ¿Hay algún renglón que engaña igual?
3. **Otra interfaz.** El sensor mira `taller0`:

   ```sh
   sudo bash red.sh ronda 3 taller0
   mkdir trabajo/s3
   suricata -r trabajo/r3.pcap -S propia/vigilancia.rules -k none -l trabajo/s3
   python3 avisar.py propia/avisar.txt 3 trabajo/r3.pcap trabajo/s3/eve.json trabajo/avisos.txt
   ```

   ¿Qué renglón te salvó? ¿Qué habrías creído si la prueba saliera solo de `taller`?
4. **Un paso que lee mal.** La misma captura de la ronda 1, sin `-k none`:

   ```sh
   mkdir trabajo/s1b
   suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -l trabajo/s1b
   python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1b/eve.json trabajo/avisos.txt
   ```

   Compará los renglones `FALLA` con los de la ronda 2: no dicen lo mismo. ¿En qué paso se cortó esta vez? Leé también el renglón de Suricata que empieza con `W: pcap`.

   Cada paquete TCP lleva una **suma de control** para saber si llegó sano. Entre equipos virtuales, el sistema la deja sin calcular, porque nada viaja por un cable. `tcpdump` guarda ese número incompleto, y Suricata descarta los paquetes por dañados.

   `-k none` le dice a Suricata que no mire esa suma y analice todos los paquetes. Sirve acá porque sabés por qué está incompleta. **No conviene** con tráfico que llegó por un cable y trae sumas malas: el equipo de destino descarta esos paquetes, y con `-k none` Suricata los analizaría igual. Podría avisar por algo que nadie recibió, o confundirse con un paquete dañado a propósito. En la clase 12 no hizo falta: esas capturas las armó un programa, con la suma bien puesta.
5. **La quinta manera.** ¿Qué pasa en `avisos.txt` si nadie corre `avisar.py`? Escribí quién lo notaría en tu red, mirando qué y a qué hora.
6. Cuando termines, `sudo bash red.sh borrar`.

Sin máquina virtual: hacé 1, 2 y 3 con los archivos de `propia/guardado/`. Para la ronda 2 usá los nombres `r2.pcap` y `s2.jsonl`, que no existen, y para la 3, `r3.pcap` y `s3.jsonl`. El 4 está en las **salidas B**, después de predecir.

**Para retomar:** guardá tus predicciones, lo que salió y la respuesta del punto 5. Este es un buen lugar para cortar.

## 4. El taller de hojalata (45 min)

Es un ensayo de la evaluación del tramo: una red con una regla de más, un sensor que no ve una zona y una alerta que no llega. Acá se resuelve con archivos.

Caso ficticio. Un taller restaura juguetes de hojalata: trenes, barcos, robots a cuerda. En octubre sumó la zona `agente`, donde un asistente de IA contesta qué juguetes hay a la venta. Todo está en `hojalata/`:

| Archivo | Qué es |
| --- | --- |
| `red.txt`, `permisos.txt` | Las zonas, y lo que tiene que pasar |
| `filtro.nft`, `sensor.txt`, `vigilancia.rules`, `avisar.txt` | Cómo están configurados el router, el sensor, las reglas y los avisos |
| `pedidos.txt` | Los nueve pedidos que se hicieron a propósito en la ronda 7 |
| `clientes.txt`, `servidores.txt`, `captura/`, `eve.jsonl`, `avisos.txt` | Lo que quedó en cada paso |
| `contadores.txt` | Lo que mostró cada `tcpdump` al terminar |

1. **Lo que se espera, primero.** Con `permisos.txt`, `vigilancia.rules` y `pedidos.txt`, y **sin abrir los resultados ni el resto de la configuración**, hacé una tabla: para cada pedido, si tiene que pasar y si tiene que salir un aviso.
2. **Los resultados.** Agregá una columna por paso y buscá cada pedido:

   ```sh
   cat hojalata/clientes.txt hojalata/servidores.txt hojalata/contadores.txt
   python3 leer.py captura hojalata/captura
   python3 leer.py eve hojalata/eve.jsonl
   cat hojalata/avisos.txt
   ```

3. Para cada pedido, anotá en `trabajo/respuestas.txt` **el primer paso en el que pasó algo distinto de lo esperado**: `filtro`, `sensor`, `regla`, `registro` o `aviso`. Si pasó todo lo esperado, `bien`. Después:

   ```sh
   nano trabajo/respuestas.txt
   bash check.sh pasos
   ```

   En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. El programa dice cuáles revisar, no la respuesta.
4. **La causa.** Recién ahora abrí la configuración. Para cada una de las tres fallas, copiá el renglón que la explica y escribí por qué la prueba de la ronda 7 salió bien igual.
5. **El arreglo.** En `trabajo/arreglo/` hay copias de `filtro.nft`, `sensor.txt` y `avisar.txt`. Cambiá lo justo:
   - que pase todo lo de `permisos.txt`, y nada más;
   - que se vea lo de las tres zonas;
   - que un evento por cada alerta llegue a los avisos;
   - que la próxima vez, si el sensor deja de ver una zona, algo lo avise. Podés contar con que `asistente` mande su prueba en cada ronda.

   En `sensor.txt` va un `tcpdump` por renglón, cada uno en una interfaz de `red.txt` y con su propio archivo en `captura/`. No uses `-i any`: guarda en un formato que Suricata 7.0.10 no lee.
6. Escribí qué esperás que cambie. Después pasá otra vez la tabla entera:

   ```sh
   bash check.sh arreglo
   ```

   **Calcula, no observa:** aplica tu filtro, tu sensor y tu lista a conexiones nuevas, y después apaga los sensores de a uno. En una red real eso se prueba de verdad.
7. Pasá la ronda 7 por tu lista corregida. ¿Qué aviso aparece ahora? ¿Y por qué sigue faltando el de `/clientes`?

   ```sh
   python3 avisar.py trabajo/arreglo/avisar.txt 7 hojalata/captura hojalata/eve.jsonl trabajo/hojalata.txt
   ```

8. Elegiste dónde poner el sensor de la zona que faltaba. ¿Qué vería en la interfaz de esa zona que no vería en `serv0`? Pensá en un pedido que el filtro corta.

Sin computadora: **salidas C**. En el punto 6, repasá a mano los cuatro puntos con tu propia tabla.

**Para retomar:** guardá la tabla, las tres causas y `trabajo/arreglo/`.

## 5. Seis casos nuevos (15 min)

En `trabajo/casos.txt` hay seis pedidos de otra red inventada, distintos cada vez. Los sensores miran la interfaz de cada zona, así que ven también lo que el filtro corta. Dos pueden cortarse en el mismo paso, y alguno está bien.

Leelos con `cat trabajo/casos.txt`, anotá el paso de cada letra en `respuestas.txt` y corré `bash check.sh ronda`. Si una falla, explicá qué renglón leíste mal. ¿En cuál te distrajo el número de paquetes perdidos?

Sin computadora: **salidas D**.

**Para retomar:** guardá los seis pasos y el que más te costó.

## 6. La fábrica de peines (25 min)

**Sin ayuda.** Caso ficticio. Son las 14:30 UTC del 14 de diciembre. El sensor de una fábrica de peines captura en la interfaz de los servidores, y cada hora empieza un archivo nuevo. A los cinco minutos de cada hora, un equipo de la zona `corte` pide `/prueba-del-sensor` con la hora como marca. Un minuto después corre el script. La otra zona, `ventas`, no manda pruebas.

```text
avisos.txt, los últimos renglones
  == ronda 10, revisada 2026-12-14T10:06:03Z
  PRUEBA  corte: bien
  == ronda 11, revisada 2026-12-14T11:06:02Z
  PRUEBA  corte: bien

registro del servidor
  11:05:01  corte  GET /prueba-del-sensor?ronda=11  200
  12:05:01  corte  GET /prueba-del-sensor?ronda=12  200
  13:05:01  corte  GET /prueba-del-sensor?ronda=13  200
  14:05:01  corte  GET /prueba-del-sensor?ronda=14  200

última alerta de cada eve.json
  ronda-11/eve.json   11:05:01  Prueba del sensor
  ronda-12/eve.json   12:05:01  Prueba del sensor
  ronda-13/eve.json   13:05:01  Prueba del sensor
  ronda-14/eve.json   14:05:01  Prueba del sensor

tcpdump, archivo de las 13
  48210 packets captured
  52400 packets received by filter
  4190 packets dropped by kernel
```

El parte del turno dice:

1. «Desde las 11:06 no hay ninguna `FALLA`: el monitoreo funciona.»
2. «A las 12:05 el filtro dejó pasar la prueba.»
3. «En `ventas` no hubo pedidos raros a la mañana: la prueba de las 11 salió bien.»
4. «Si buscamos un pedido de las 13 y no está en la captura, no alcanza para decir que no existió.»
5. «Reiniciemos el sensor, que es lo que se cortó.»

Entregá:

- un dictamen de cada punto: se sostiene o no, y con qué renglón. «No se sostiene» incluye lo que puede ser cierto y estos renglones no alcanzan a mostrar;
- en qué paso se corta la prueba de las 12, y qué dos evidencias lo encierran;
- qué correrías a mano, una sola cosa, para confirmarlo, y qué esperás ver;
- qué porcentaje perdió el sensor a las 13, y qué harías con ese dato;
- dos cambios para que la próxima vez alguien se entere, y cómo probarías cada uno;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Para comparar, o para trabajar sin computadora. Las A y las B salieron de correr esta práctica el 23 de diciembre de 2026 en un contenedor Debian 13, con Suricata 7.0.10. En tu máquina cambian las horas y puede cambiar la cantidad de paquetes. Los datos de las C y las D son inventados; las alertas del taller las escribió Suricata al leer esas capturas.

### A. Tu sensor, ronda 1

Mirala después de predecir, en el punto 2 de la parte 2.

```text
$ cat servidor.txt
21:37:55  10.15.1.10  :80  GET /prueba-del-sensor?ronda=1  200
21:37:55  10.15.3.10  :80  GET /prueba-del-sensor?ronda=1  200
21:37:55  10.15.3.10  :80  GET /sueldos  200

$ cat r1.txt
tcpdump: listening on serv0, link-type EN10MB (Ethernet), snapshot length 262144 bytes
37 packets captured
37 packets received by filter
0 packets dropped by kernel

$ python3 leer.py captura propia/guardado/r1.pcap
propia/guardado/r1.pcap: conexiones: 3
  21:37:55  10.15.1.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=1  200
  21:37:55  10.15.3.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=1  200
  21:37:55  10.15.3.10 -> 10.15.2.10:80  GET /sueldos  200

$ python3 leer.py eve propia/guardado/s1.jsonl
propia/guardado/s1.jsonl: alertas: 3
  21:37:55  10.15.1.10 -> 10.15.2.10:80  1001500  Prueba del sensor
  21:37:55  10.15.3.10 -> 10.15.2.10:80  1001500  Prueba del sensor
  21:37:55  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos

$ python3 avisar.py …
== ronda 1, revisada 2026-12-23T21:37:57Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
PRUEBA  taller: bien
PRUEBA  agente: bien
```

### B. Las cuatro maneras

Mirala después de predecir cada ronda. Los bloques de `avisos.txt` están en el orden de la parte 3: después de la ronda 1 vienen el punto 1, el 2, el 3 y el 4.

```text
$ python3 leer.py captura propia/guardado/r3.pcap
propia/guardado/r3.pcap: conexiones: 1
  21:37:59  10.15.1.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=3  200

$ cat avisos.txt
== ronda 1, revisada 2026-12-23T21:37:57Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
PRUEBA  taller: bien
PRUEBA  agente: bien
== ronda 2, revisada 2026-12-23T21:37:58Z
FALLA   taller: la prueba no está en la captura
FALLA   agente: la prueba no está en la captura
== ronda 2, revisada 2026-12-23T21:37:58Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
FALLA   taller: la prueba no está en la captura
FALLA   agente: la prueba no está en la captura
== ronda 3, revisada 2026-12-23T21:38:00Z
PRUEBA  taller: bien
FALLA   agente: la prueba no está en la captura
== ronda 1, revisada 2026-12-23T21:38:00Z
FALLA   taller: la prueba está en la captura, pero no hay alerta
FALLA   agente: la prueba está en la captura, pero no hay alerta
```

En el punto 4, Suricata mostró además este renglón:

```text
W: pcap: 1/1th of packets have an invalid checksum, consider setting pcap-file.checksum-checks variable to no or use '-k none' option on command line.
```

### C. El taller de hojalata

Primero, lo que se espera:

```text
$ cat red.txt
zona        interfaz de r1   red             equipos
taller      taller0          10.16.1.0/24    torno 10.16.1.11, pintura 10.16.1.12
oficina     ofi0             10.16.2.0/24    mostrador 10.16.2.21, cuentas 10.16.2.22
agente      agente0          10.16.3.0/24    asistente 10.16.3.31
servidores  serv0            10.16.4.0/24    catalogo 10.16.4.10, planos 10.16.4.20, cobros 10.16.4.30

$ cat permisos.txt
id  desde                          hacia     puerto    para qué
C1  cualquier equipo de taller     planos    TCP 80    ver, cambiar y borrar planos
C2  mostrador                      catalogo  TCP 80    atender y cambiar precios
C3  cuentas                        cobros    TCP 8080  cobrar
C4  asistente                      catalogo  TCP 80    contestar qué juguetes hay

Lo que no está en esta lista no tiene que pasar. La red usa solo IPv4.

$ cat vigilancia.rules
alert http 10.16.0.0/16 any -> 10.16.4.0/24 any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba-del-sensor"; startswith; sid:1001600; rev:1;)
alert http 10.16.3.0/24 any -> 10.16.4.10 any (msg:"El asistente pide la lista de clientes"; flow:established,to_server; http.uri; content:"/clientes"; startswith; sid:1001601; rev:1;)
alert http 10.16.1.0/24 any -> 10.16.4.20 any (msg:"Borran un plano"; flow:established,to_server; http.method; content:"DELETE"; http.uri; content:"/planos/"; startswith; sid:1001612; rev:1;)
alert http 10.16.2.0/24 any -> 10.16.4.10 any (msg:"Cambian un precio"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/precios/"; startswith; sid:1001603; rev:1;)

$ cat pedidos.txt
id  hora UTC  desde      hacia          pedido
E1  13:00:02  torno      planos:80      GET /prueba-del-sensor?ronda=7
E2  13:00:03  mostrador  catalogo:80    GET /prueba-del-sensor?ronda=7
E3  13:01:10  mostrador  catalogo:80    PUT /precios/12
E4  13:02:25  pintura    planos:80      DELETE /planos/7
E5  13:03:40  asistente  catalogo:80    GET /clientes
E6  13:04:15  asistente  cobros:8080    GET /saldos
E7  13:05:05  torno      cobros:8080    GET /saldos
E8  13:06:30  pintura    planos:80      GET /planos/7
E9  13:07:10  cuentas    cobros:8080    GET /saldos
```

Después, lo que quedó en cada paso:

```text
$ cat clientes.txt
id  qué vio quien pidió
E1  contestó 200
E2  contestó 200
E3  contestó 200
E4  contestó 200
E5  contestó 200
E6  contestó 200
E7  sin respuesta en 2 segundos
E8  contestó 200
E9  contestó 200

$ cat servidores.txt
13:00:02  planos    10.16.1.11  :80  GET /prueba-del-sensor?ronda=7  200
13:00:03  catalogo  10.16.2.21  :80  GET /prueba-del-sensor?ronda=7  200
13:01:10  catalogo  10.16.2.21  :80  PUT /precios/12  200
13:02:25  planos    10.16.1.12  :80  DELETE /planos/7  200
13:03:40  catalogo  10.16.3.31  :80  GET /clientes  200
13:04:15  cobros    10.16.3.31  :8080  GET /saldos  200
13:06:30  planos    10.16.1.12  :80  GET /planos/7  200
13:07:10  cobros    10.16.2.22  :8080  GET /saldos  200

$ cat contadores.txt
taller.pcap
26 packets captured
26 packets received by filter
0 packets dropped by kernel
oficina.pcap
24 packets captured
24 packets received by filter
0 packets dropped by kernel

$ python3 leer.py captura hojalata/captura
hojalata/captura: conexiones: 7
  13:00:02  10.16.1.11 -> 10.16.4.20:80  GET /prueba-del-sensor?ronda=7  200
  13:00:03  10.16.2.21 -> 10.16.4.10:80  GET /prueba-del-sensor?ronda=7  200
  13:01:10  10.16.2.21 -> 10.16.4.10:80  PUT /precios/12  200
  13:02:25  10.16.1.12 -> 10.16.4.20:80  DELETE /planos/7  200
  13:05:05  10.16.1.11 -> 10.16.4.30:8080  sin respuesta
  13:06:30  10.16.1.12 -> 10.16.4.20:80  GET /planos/7  200
  13:07:10  10.16.2.22 -> 10.16.4.30:8080  GET /saldos  200

$ python3 leer.py eve hojalata/eve.jsonl
hojalata/eve.jsonl: alertas: 4
  13:00:02  10.16.1.11 -> 10.16.4.20:80  1001600  Prueba del sensor
  13:00:03  10.16.2.21 -> 10.16.4.10:80  1001600  Prueba del sensor
  13:01:10  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
  13:02:25  10.16.1.12 -> 10.16.4.20:80  1001612  Borran un plano

$ cat avisos.txt
== ronda 7, revisada 2026-12-09T13:10:02Z
ALERTA  2026-12-09T13:01:10Z  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
PRUEBA  taller: bien
PRUEBA  oficina: bien
```

Y al final, la configuración, para buscar las causas:

```text
$ cat filtro.nft
table inet hojalata {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ct state established,related accept
		iifname "taller0" ip saddr 10.16.1.0/24 ip daddr 10.16.4.20 tcp dport 80 accept comment "motivo: C1 planos; dueño: Nadia; revisar: 2027-03-01"
		iifname "ofi0" ip saddr 10.16.2.21 ip daddr 10.16.4.10 tcp dport 80 accept comment "motivo: C2 catálogo; dueño: Bruno; revisar: 2027-03-01"
		iifname "ofi0" ip saddr 10.16.2.22 ip daddr 10.16.4.30 tcp dport 8080 accept comment "motivo: C3 cobros; dueño: Bruno; revisar: 2027-03-01"
		iifname "agente0" ip saddr 10.16.3.31 ip daddr 10.16.4.10 tcp dport 80 accept comment "motivo: C4 catálogo; dueño: Nadia; revisar: 2027-03-01"
		iifname "agente0" ip saddr 10.16.3.0/24 ip daddr 10.16.4.0/24 tcp dport { 80, 8080 } accept comment "motivo: instalar el asistente; dueño: Nadia; revisar: 2026-10-30"
	}
}

$ cat sensor.txt
# Los sensores corren en r1. Suricata lee después toda la carpeta captura/.
tcpdump -i taller0 -U -w captura/taller.pcap
tcpdump -i ofi0 -U -w captura/oficina.pcap

$ cat avisar.txt
prueba 1001600               # la regla que reconoce el evento de prueba
alerta 1001601               # El asistente pide la lista de clientes
alerta 1001621               # Borran un plano
alerta 1001603               # Cambian un precio
zona taller 10.16.1.11       # desde dónde tiene que llegar una prueba en cada ronda
zona oficina 10.16.2.21
```

### D. La ronda 5

Es lo que escribe `bash preparar.sh 5` en `trabajo/casos.txt`.

```text
== caso a
se espera    que el filtro lo corte y ningún aviso
cliente      17:06:41  10.17.1.35  GET /turnos  200
filtro       lo dejó pasar
servidor     17:06:41  10.17.1.35  GET /turnos  200
captura      17:06:41  10.17.1.35 -> 10.17.4.9:80  GET /turnos  200  (perdidos por el kernel: 11)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T17:06, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso b
se espera    que conteste y que salga un aviso de 1001700
cliente      10:08:44  10.17.2.21  GET /prueba-del-sensor?ronda=76  sin respuesta
filtro       lo descartó
servidor     nada de ese origen a esa hora
captura      10:08:44  10.17.2.21 -> 10.17.4.9:80  sin respuesta  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T10:08, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso c
se espera    que conteste y que salga un aviso de 1001704
cliente      11:55:15  10.17.1.24  GET /nomina  200
filtro       lo dejó pasar
servidor     11:55:15  10.17.1.24  GET /nomina  200
captura      11:55:15  10.17.1.24 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T11:55, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso d
se espera    que conteste y que salga un aviso de 1001704
cliente      11:44:17  10.17.3.24  GET /nomina  200
filtro       lo dejó pasar
servidor     11:44:17  10.17.3.24  GET /nomina  200
captura      11:44:17  10.17.3.24 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: una alerta de 1001704
eve.json     último renglón: 2026-12-15T11:44, con la alerta de 1001704
avisos.txt   tiene el renglón de 1001704

== caso e
se espera    que conteste y que salga un aviso de 1001708
cliente      13:04:26  10.17.1.20  GET /llaves  200
filtro       lo dejó pasar
servidor     13:04:26  10.17.1.20  GET /llaves  200
captura      nada de ese origen a esa hora  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T13:04, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso f
se espera    que conteste y que salga un aviso de 1001704
cliente      10:19:27  10.17.3.32  GET /nomina  200
filtro       lo dejó pasar
servidor     10:19:27  10.17.3.32  GET /nomina  200
captura      10:19:27  10.17.3.32 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 3)
a mano       Suricata otra vez sobre esa captura: una alerta de 1001704
eve.json     último renglón: 2026-12-15T10:19, con la alerta de 1001704
avisos.txt   nada sobre ese pedido
```

> **Fuentes:** [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html) y [Command Line Options](https://docs.suricata.io/en/suricata-7.0.10/command-line-options.html), de la documentación de Suricata 7.0.10 (Open Information Security Foundation, CC BY-NC 4.0, solo enlace), y [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), en inglés. Los programas, las redes y los casos son propios.
