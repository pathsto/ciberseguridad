# Treinta paquetes, unos pocos renglones y dos series

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel o en una planilla y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno captura tráfico ni mira tu red, y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. La definición y un paquete (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/08-flujos
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. Leé en inglés, en el [§2 del RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html#section-2), las definiciones de «Observation Point», «Traffic Flow or Flow» y «Flow Key». Son menos de dos páginas. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué dos cosas ponen el límite de un flujo, además de las propiedades en común?
   - ¿Los cinco datos de la clase son obligatorios para el RFC, o son una elección?
   - ¿Qué frase dice que la ida y la vuelta no van juntas?
3. Leé también el [§5.1.1 del RFC 5470](https://www.rfc-editor.org/rfc/rfc5470.html#section-5.1.1), «Flow Expiration». Da tres motivos para cerrar un flujo. ¿Cuál usa el script de esta clase? ¿Qué pasaría con un silencio de 0?
4. Mirá la captura, un renglón por paquete:

   ```sh
   python3 flujos.py mostrar datos/captura.pcap
   ```

   Es del mariposario de la lectura, el 4 de noviembre de 2026. Los equipos son la boletería (`10.8.1.11`), la oficina (`10.8.1.12`) y `clima` (`10.8.1.21`), que mide temperatura y humedad en las salas. Los servidores son el registro de visitas (`10.8.2.10`) y el de nombres, o DNS (`10.8.2.53`). El sensor está en el router que une las dos redes.
5. **La predicción.** En el paquete 10, ¿qué número sumarías a su flujo y de qué columna sale? ¿Cuántos bytes de diferencia hay entre las dos columnas, y a qué se deben?

**Si tenés `tcpdump`** (viene con macOS; en Linux puede faltar, y no hace falta instalarlo), podés ver el paquete 10 con todos sus detalles. Leer un archivo no pide `sudo`. `TZ=UTC` muestra las horas en UTC, `-nn` deja los números sin traducir a nombres, `-v` agrega los detalles de IP y `-r` lee un archivo en lugar de mirar la red:

```sh
TZ=UTC tcpdump -nn -v -r datos/captura.pcap 'tcp port 50112'
```

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tus respuestas de los puntos 2, 3 y 5.

## 2. Agrupar a mano (45 min)

Acá no uses todavía `flujos.py agrupar`.

1. **Elegí el silencio.** Mirá la columna de horas: ¿qué pausas hay entre paquetes con los mismos cinco datos? Elegí cuántos segundos cierran un flujo y escribí **por qué**: qué pausa te parece normal y cuál querés que se note. Cualquier número mayor que cero sirve si lo explicás. Anotá solo el número, en segundos, en el renglón `silencio` de `trabajo/respuestas.txt`. El motivo va en tus notas.
2. **Predecí** cuántos flujos van a salir y cuánto suman todos los paquetes y todos los bytes.
3. Agrupá los treinta paquetes. Un camino cómodo: en la tabla, poné una letra al lado de cada paquete, la misma si van juntos. Cuando termines, ningún paquete queda sin letra.
4. Escribí un renglón por flujo en `trabajo/flujos.csv`, debajo de los nombres de los campos:

   ```text
   inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
   ```

   Podés abrirlo con un editor de texto o con una planilla de cálculo y guardarlo como CSV. Las horas van en UTC, como `13:20:02.110`; la fecha es opcional. Los números, sin puntos de miles. El orden de los renglones no importa.
5. Sumá tus columnas `paquetes` y `bytes`. ¿Cuánto tienen que dar? Si no dan, buscá el error antes de seguir.

**Para retomar:** guardá la tabla con las letras, `flujos.csv` y tu motivo para el silencio.

## 3. Comparar con un script (20 min)

1. Anotá en qué renglón confiás menos. Después:

   ```sh
   bash check.sh flujos
   ```

   Dice qué renglón y qué campo revisar, no la respuesta. Lee tu silencio y arma los flujos con él: si tu motivo es otro y tu número también, igual coincide.
2. Abrí `flujos.py` y leé la función `agrupar`. Son unas quince líneas. ¿Qué línea decide si un paquete abre un flujo nuevo? ¿Dónde está la regla de «más de», y no «igual o más»?
3. **Predecí** cuántos flujos hay con 10, 30, 60 y 120 segundos, y qué números no van a cambiar. Comprobalo:

   ```sh
   python3 flujos.py agrupar datos/captura.pcap 10
   python3 flujos.py agrupar datos/captura.pcap 30
   python3 flujos.py agrupar datos/captura.pcap 60
   python3 flujos.py agrupar datos/captura.pcap 120
   ```

4. Con el resumen solo, sin volver a la captura, escribí **tres preguntas que ya no podés contestar**. Después volvé a la captura con `tcpdump` y la opción `-A`, que muestra el texto de los paquetes, o a las salidas A, y mirá el paquete 27: ¿qué sabías ahí sobre la pausa de `clima` que se perdió al resumir?

   ```sh
   TZ=UTC tcpdump -nn -A -r datos/captura.pcap 'udp port 9125'
   ```

Sin Linux ni macOS: **salidas B**, después de terminar la parte 2. Si elegiste otro silencio, revisá con la suma: 30 paquetes y 6.820 bytes.

**Para retomar:** guardá lo que corregiste y tus tres preguntas. Este es un buen lugar para cortar.

## 4. Los mismos paquetes, contados por Zeek (25 min)

`datos/conn.log` lo escribió Zeek 9.0.2 al leer esta misma captura. No hay que instalarlo.

1. **Predecí** cuántos renglones va a tener. Acordate de que junta la ida y la vuelta, y de que por defecto corta UDP después de 1 minuto sin paquetes y TCP después de 5.
2. Miralo. Cada renglón es un objeto JSON, un formato de texto con pares de nombre y valor. Este comando pone cada campo en su línea:

   ```sh
   python3 -m json.tool --json-lines < datos/conn.log
   ```

3. Hacé una tabla con un renglón por cada uno de Zeek y, al lado, cuáles de tus flujos junta. Compará `orig_pkts` y `orig_ip_bytes` con la ida, y `resp_pkts` y `resp_ip_bytes` con la vuelta. ¿Están en el mismo orden que los tuyos?
4. Explicá cada diferencia. Para cada una decidí si viene **del silencio** o **de cómo arma el renglón la herramienta**:
   - la cantidad de renglones;
   - el renglón de la boletería: sumale `duration` a `ts` y comparalo con tu `fin` de la ida;
   - los dos renglones de `clima`, si elegiste más de 90 segundos.
5. Mirá `conn_state` en el renglón de la oficina, el que va al puerto 8443. La [referencia de Zeek](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html), en inglés, dice qué significa cada valor. ¿Qué paquete falta en la captura, y qué te dice eso sobre la palabra «inicio»?

Sin Linux ni macOS: **salidas C**.

**Para retomar:** guardá la tabla y tus explicaciones.

## 5. Dos series sin respuesta (30 min)

Son flujos ya armados, de las 13:40 a las 13:53, en la misma red. El sensor ve pasar tanto la ida como la vuelta.

1. Abrí `datos/serie-1.csv` y `datos/serie-2.csv` y miralas un minuto, sin contar. ¿Qué te parece que está pasando en cada una? Escribilo.
2. **Predecí**, para cada serie, cuántos valores distintos hay en `origen`, `puerto_origen`, `destino` y `puerto_destino`. Comprobalo:

   ```sh
   python3 flujos.py contar datos/serie-1.csv
   python3 flujos.py contar datos/serie-2.csv
   ```

3. ¿Qué campos distinguen las series y cuáles no? Fijate también en `paquetes`, `bytes` y el horario.
4. Para cada serie escribí tres cosas: una frase que los renglones **prueban**, dos explicaciones distintas que siguen en pie y **un dato** que las separaría, con dónde lo buscarías.
5. **Una ronda nueva.** `trabajo/` trae cuatro series, de la A a la D. Para cada una escribí en `trabajo/respuestas.txt` la forma y si hay vuelta:

   | Forma | Qué pasa |
   | --- | --- |
   | `muchos-a-uno` | Muchos equipos van al mismo servicio de un servidor |
   | `uno-a-puertos` | Un equipo va a muchos puertos de un servidor |
   | `uno-a-equipos` | Un equipo va al mismo puerto de muchos servidores |
   | `uno-a-uno` | Un equipo insiste con el mismo servicio |

   Después de la forma va `con` si hay renglones de vuelta y `sin` si no los hay, por ejemplo `A uno-a-uno sin`. Anotá cuál te da más dudas y corré `bash check.sh series`.
6. En las series que son `con`, ¿qué sabés que no sabrías si fueran `sin`? ¿Y qué seguís sin saber?

Sin Linux ni macOS: **salidas D**, que traen la ronda 3.

**Para retomar:** guardá tus frases del punto 4 y el número de ronda, que está en `trabajo/numero.txt`.

## 6. El taller de globos (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Un taller repara globos aerostáticos y guarda los planos de cada vela en un servidor. El sensor está en el router que une los equipos (`10.6.1.0/24`) con los servidores (`10.6.2.0/24`). El taller está en una zona horaria tres horas detrás de UTC. La tabla se escribió para la clase; no es la salida de un programa.

**A.** Los flujos del 12 de noviembre, de 02:10 a 02:20 UTC, con 60 segundos de silencio:

| | inicio | fin | origen | destino | protocolo | paquetes | bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 02:10:04 | 02:10:41 | 10.6.1.15:41022 | 10.6.2.30:8443 | tcp | 4.210 | 6.180.300 |
| 2 | 02:10:04 | 02:10:41 | 10.6.2.30:8443 | 10.6.1.15:41022 | tcp | 2.100 | 109.608 |
| 3 | 02:12:30 | 02:12:33 | 10.6.1.15:41100 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 4 | 02:13:30 | 02:13:33 | 10.6.1.15:41101 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 5 | 02:14:30 | 02:14:33 | 10.6.1.22:50210 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 6 | 02:15:10 | 02:15:12 | 10.6.1.22:50214 | 10.6.2.31:8443 | tcp | 14 | 5.200 |
| 7 | 02:15:10 | 02:15:12 | 10.6.2.31:8443 | 10.6.1.22:50214 | tcp | 12 | 9.100 |

**B.** El `conn.log` de Zeek del mismo sensor tiene, para las 02:10:04, un solo renglón: `orig_pkts` 4.210, `orig_ip_bytes` 6.180.300, `resp_pkts` 2.100, `resp_ip_bytes` 109.608.

**C.** El contador de paquetes perdidos del sensor marca 0 en ese período.

Este es el informe que te pasan:

1. «`10.6.1.15` recorrió puertos: en cuatro minutos usó el 41022, el 41100 y el 41101.»
2. «Pasaron paquetes por unos 6,2 MB desde `10.6.1.15` hacia `10.6.2.30`, en menos de un minuto.»
3. «El plano se subió completo.»
4. «Zeek tiene un renglón donde nosotros tenemos dos: a uno de los dos le falta la mitad.»
5. «Hubo movimiento a las dos de la mañana, con el taller cerrado.»
6. «Desde las 02:12:30, el sensor no vio respuestas de `10.6.2.30` en el puerto 8443.»
7. «Alguien apagó `10.6.2.30`.»

Entregá:

- un dictamen de cada punto: se sostiene, está equivocado o falta evidencia, y con qué renglón o dato;
- qué agrega el par de renglones 6 y 7 para entender la falla, y qué no;
- los dos primeros datos que pedirías, dónde los buscarías y qué cambiaría según lo que encuentres;
- un renglón que escribirías vos en lugar del punto 7.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3 y `tcpdump` 4.99.4. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** `flujos.py mostrar datos/captura.pcap`:

```text
 n  hora UTC      origen             destino            prot  flags    datos    IP
 1  13:20:00.000  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
 2  13:20:02.100  10.8.1.11:33517    10.8.2.53:53       udp   -           44    72
 3  13:20:02.104  10.8.2.53:53       10.8.1.11:33517    udp   -           60    88
 4  13:20:02.110  10.8.1.11:50112    10.8.2.10:8443     tcp   SYN          0    60
 5  13:20:02.112  10.8.2.10:8443     10.8.1.11:50112    tcp   SYN+ACK      0    60
 6  13:20:02.113  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK          0    52
 7  13:20:03.200  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK         80   132
 8  13:20:03.260  10.8.2.10:8443     10.8.1.12:41830    tcp   ACK        900   952
 9  13:20:03.262  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK          0    52
10  13:20:04.500  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK        400   452
11  13:20:04.503  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK          0    52
12  13:20:09.020  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK       1448  1500
13  13:20:09.021  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK       1448  1500
14  13:20:09.030  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK          0    52
15  13:20:09.400  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK        120   172
16  13:20:09.405  10.8.1.11:50112    10.8.2.10:8443     tcp   FIN+ACK      0    52
17  13:20:09.408  10.8.2.10:8443     10.8.1.11:50112    tcp   FIN+ACK      0    52
18  13:20:09.409  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK          0    52
19  13:20:20.004  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
20  13:20:40.003  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
21  13:20:47.900  10.8.1.12:40211    10.8.2.53:53       udp   -           44    72
22  13:20:47.903  10.8.2.53:53       10.8.1.12:40211    udp   -           60    88
23  13:20:48.300  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK         95   147
24  13:20:48.371  10.8.2.10:8443     10.8.1.12:41830    tcp   ACK        640   692
25  13:20:48.373  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK          0    52
26  13:21:00.006  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
27  13:22:30.010  10.8.1.21:49200    10.8.2.10:9125     udp   -           32    60
28  13:22:50.008  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
29  13:23:10.011  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
30  13:23:30.009  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
```

El paquete 10 con `tcpdump -v`:

```text
13:20:04.500000 IP (tos 0x0, ttl 64, id 10, offset 0, flags [DF], proto TCP (6), length 452)
    10.8.1.11.50112 > 10.8.2.10.8443: Flags [P.], cksum 0xfcdd (correct), seq 1:401, ack 1, win 502, options [nop,nop,TS val 4028 ecr 4025], length 400
```

El texto que llevan los paquetes 26 y 27:

```text
26  sala=1 temp=26.5 hum=80
27  sala=1 temp=26.9 hum=83 reinicio
```

**Salidas B.** Cuántos flujos da `agrupar` con cada silencio. La lista completa con 60 está en la solución:

```text
10    18 flujos, 30 paquetes, 6820 bytes
30    12 flujos, 30 paquetes, 6820 bytes
60    10 flujos, 30 paquetes, 6820 bytes
120    9 flujos, 30 paquetes, 6820 bytes
```

**Salidas C.** Los campos de `conn.log` que usa la parte 4, en el orden en que los escribió Zeek:

| ts | orig | resp | proto | duration | conn_state | orig_pkts | orig_ip_bytes | resp_pkts | resp_ip_bytes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13:20:02.100 | 10.8.1.11:33517 | 10.8.2.53:53 | udp | 0.004 | SF | 1 | 72 | 1 | 88 |
| 13:20:02.110 | 10.8.1.11:50112 | 10.8.2.10:8443 | tcp | 7.298 | SF | 7 | 3668 | 5 | 388 |
| 13:20:47.900 | 10.8.1.12:40211 | 10.8.2.53:53 | udp | 0.003 | SF | 1 | 72 | 1 | 88 |
| 13:20:00.000 | 10.8.1.21:49200 | 10.8.2.10:9125 | udp | 60.006 | S0 | 4 | 204 | 0 | 0 |
| 13:22:30.010 | 10.8.1.21:49200 | 10.8.2.10:9125 | udp | 59.999 | S0 | 4 | 213 | 0 | 0 |
| 13:20:03.200 | 10.8.1.12:41830 | 10.8.2.10:8443 | tcp | 45.173 | OTH | 4 | 383 | 2 | 1644 |

**Salidas D.** Los primeros cuatro renglones de cada serie y la cuenta de las dos:

```text
$ head -5 datos/serie-1.csv
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:40:36.609Z,2026-11-04T13:40:39.623Z,10.8.1.17,54058,10.8.2.10,8443,tcp,3,180
2026-11-04T13:41:18.720Z,2026-11-04T13:41:18.720Z,10.8.1.25,59257,10.8.2.10,8443,tcp,1,60
2026-11-04T13:42:02.481Z,2026-11-04T13:42:05.484Z,10.8.1.16,34877,10.8.2.10,8443,tcp,3,180
2026-11-04T13:42:38.506Z,2026-11-04T13:42:38.506Z,10.8.1.18,55765,10.8.2.10,8443,tcp,1,60
$ python3 flujos.py contar datos/serie-1.csv
hacia los servidores (10.8.2.x): 24 renglones
  origen           12 distintos
  puerto_origen    24 distintos
  destino           1 distinto
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ head -5 datos/serie-2.csv
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:40:30.683Z,2026-11-04T13:40:30.683Z,10.8.1.37,46463,10.8.2.10,3389,tcp,1,60
2026-11-04T13:41:13.251Z,2026-11-04T13:41:14.258Z,10.8.1.37,35060,10.8.2.10,6379,tcp,2,120
2026-11-04T13:41:19.481Z,2026-11-04T13:41:22.488Z,10.8.1.37,35561,10.8.2.10,5432,tcp,3,180
2026-11-04T13:42:13.568Z,2026-11-04T13:42:16.592Z,10.8.1.37,49838,10.8.2.10,8080,tcp,3,180
$ python3 flujos.py contar datos/serie-2.csv
hacia los servidores (10.8.2.x): 24 renglones
  origen            1 distinto
  puerto_origen    24 distintos
  destino           1 distinto
  puerto_destino   24 distintos
hacia los equipos (10.8.1.x): 0 renglones
```

La ronda 3:

```text
$ python3 flujos.py contar trabajo/serie-A.csv
hacia los servidores (10.8.2.x): 13 renglones
  origen            1 distinto
  puerto_origen    13 distintos
  destino          13 distintos
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ python3 flujos.py contar trabajo/serie-B.csv
hacia los servidores (10.8.2.x): 14 renglones
  origen            1 distinto
  puerto_origen    14 distintos
  destino           1 distinto
  puerto_destino   14 distintos
hacia los equipos (10.8.1.x): 14 renglones
  origen            1 distinto
  puerto_origen    14 distintos
  destino           1 distinto
  puerto_destino   14 distintos
$ python3 flujos.py contar trabajo/serie-C.csv
hacia los servidores (10.8.2.x): 16 renglones
  origen            9 distintos
  puerto_origen    16 distintos
  destino           1 distinto
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ python3 flujos.py contar trabajo/serie-D.csv
hacia los servidores (10.8.2.x): 15 renglones
  origen            1 distinto
  puerto_origen    15 distintos
  destino          15 distintos
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
```
