# Cuatro capturas y seis preguntas

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel con las salidas guardadas del final, y comparás con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos: ninguno captura tráfico ni mira tu red, y nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## La red del caso

Caso ficticio. Una salina embolsa sal y la despacha en camiones. Tiene una oficina, y la casa central está en otra ciudad.

```text
 oficina 10.7.1.0/24                    router r1                        internet
 +-----------+                    +--------------------+
 | despacho  |--+                 |                    |---- 192.0.2.80
 | 10.7.1.11 |  |                 | wg0   10.7.9.2     |
 +-----------+  |   +--------+    |  (hacia el túnel)  |
 | balanza   |--+---| switch |----| lan0         wan0  |==== 198.51.100.40
 | 10.7.1.20 |  |   +--------+    |  10.7.1.1          |     casa central:
 +-----------+  |                 |        203.0.113.9 |     romaneo 10.7.50.10
 | agente    |--+                 +--------------------+     y otros servidores
 | 10.7.1.30 |
 +-----------+
```

- `despacho` arma las cargas. `balanza` pesa las bolsas y le manda cada peso por UDP. En `agente` trabaja un agente de IA que lee los pedidos.
- `romaneo` es el servidor de la casa central que guarda el peso de cada carga. Le hablan solo los equipos de la oficina; `r1`, por su cuenta, no.
- Lo que va a la casa central sale por un túnel de WireGuard. Antes de entrar al túnel, `r1` cambia la dirección de origen por la suya, `10.7.9.2`. El resto sale directo a internet, como `203.0.113.9`.
- La oficina está tres horas detrás de UTC. `r1` toma la hora por NTP. `despacho`, no.

Hay cuatro sensores a prueba. Los tres del router usan el mismo reloj:

| Captura | Dónde se tomó |
| --- | --- |
| `equipo` | En `despacho` |
| `antes` | En `r1`, interfaz `lan0`: antes del NAT |
| `despues` | En `r1`, interfaz `wg0`: después del NAT, antes de que el túnel cifre |
| `tunel` | En `r1`, interfaz `wan0`: el cable de afuera |

## 1. Qué dice la guía (25 min)

1. Abrí la [SP 800-94 del NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), en inglés, y leé el §4.2.2, «Network Architectures and Sensor Locations»: páginas 4-4 a 4-7, que son la 38 a la 41 en el visor de PDF. Es de 2007: buscá las ideas, no los productos. *IDPS* es un sistema que detecta intrusiones y puede frenarlas.
2. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué recibe un sensor pasivo?
   - ¿Por qué un *spanning port* puede no ver todo el tráfico? Encontrá dos motivos.
   - ¿Qué cuesta instalar un *network tap* que un *spanning port* no cuesta?
   - ¿Qué puede pasar si dos sensores ven, cada uno, una parte del mismo hecho?
   - Según el último párrafo, ¿cuándo conviene cada modo?
3. En la salina, ¿dónde pondría la guía el primer sensor? ¿Qué frase te lo hace pensar?

Si el PDF no abre, probá desde la [página de la publicación](https://csrc.nist.gov/pubs/sp/800/94/final). Si tampoco, contestá con la lectura 1 y anotá que quedó sin cotejar.

**Para retomar:** guardá tus respuestas.

## 2. La misma conexión, cuatro veces (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/07-donde-poner-un-sensor
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, donde vas a escribir.
2. Mirá la captura tomada en `despacho`:

   ```sh
   python3 sensor.py mostrar capturas/equipo.pcap
   ```

   Hay un renglón por paquete. `hora` es la que anotó el sensor, en UTC. `bytes` es el tamaño del paquete IP entero.
3. Una conexión va de `despacho` a `romaneo`, puerto 8443. **Predecí**, para su primer paquete, qué origen y qué destino vas a ver en `antes`, en `despues` y en `tunel`. Escribilo antes de mirar.
4. Comprobalo:

   ```sh
   python3 sensor.py mostrar capturas/antes.pcap
   python3 sensor.py mostrar capturas/despues.pcap
   python3 sensor.py mostrar capturas/tunel.pcap
   ```

5. Hacé una tabla con ese primer paquete en los cuatro lugares: número de renglón, hora, origen, destino y bytes. ¿Qué cambia de un lugar a otro? Hay una hora que no cierra: anotala, se resuelve en la parte 4.
6. En `tunel`, ese paquete mide 124 bytes y en `despues`, 60. ¿De dónde salen los que sobran? Con `tunel` sola, ¿qué podés decir de lo que pasó a las 14:05:58? ¿Y con `despues`?

**Si tenés `tcpdump`** (viene con macOS; en Linux puede faltar, y no hace falta instalarlo), podés abrir las mismas capturas. Leer un archivo no pide `sudo`. `TZ=UTC` muestra las horas en UTC, `-nn` deja los números sin traducir a nombres y `-r` lee un archivo en lugar de mirar la red:

```sh
TZ=UTC tcpdump -nn -r capturas/despues.pcap
```

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá tu predicción y la tabla.

## 3. Seis preguntas y dos sensores (35 min)

La salina puede mantener **dos** de los cuatro sensores. Esto es lo que quiere poder contestar:

| | Pregunta | Dato que hace falta |
| --- | --- | --- |
| 1 | ¿Rechazó `romaneo` alguna conexión de la oficina? | Un `RST` que venga de `romaneo` |
| 2 | ¿Qué direcciones de internet le hablaron al puerto 22 de `r1`? | El origen de cada una |
| 3 | ¿Qué equipo de la oficina le habló a `192.0.2.80`? | La dirección del equipo |
| 4 | ¿Le llegaron a `despacho` los pesos de `balanza`? | Los paquetes entre los dos |
| 5 | ¿Cuándo fue la última vez que la oficina habló con `romaneo`? | La hora del último paquete, de cualquier equipo |
| 6 | ¿Desde qué dirección de internet llegan los paquetes del túnel? | El origen, por afuera |

El puerto 22 es el de SSH, con el que se administra un equipo a distancia.

1. Para cada pregunta, anotá qué lugares la contestan. Acordate de las dos condiciones: que pasen **todos** los paquetes que hacen falta, sea cual sea la respuesta, y que se pueda **leer** el dato. Apoyá cada «sí» en un número de paquete.
2. ¿Qué contestaría a la pregunta 5 alguien que mira solo `equipo`? ¿Qué le avisaría que está mal?
3. Escribí los seis pares posibles y cuántas preguntas contesta cada uno. ¿Cuál elegís? ¿Qué quedó sin contestar?
4. Pasalo a `trabajo/respuestas.txt`, en la sección de la parte 3, y comprobá:

   ```sh
   nano trabajo/respuestas.txt
   bash check.sh lugares
   ```

   En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. El programa dice qué revisar, no la respuesta.
5. **Lo que no ve ninguno.** Escribí un intercambio entre dos equipos de esta red que no aparecería en ninguna de las cuatro capturas. ¿Qué pondrías para verlo, y qué costo tendría?
6. Inventá una séptima pregunta que se conteste solo desde `despues`.

Sin Linux ni macOS: hacé los puntos 1 a 3, 5 y 6 con las **salidas A**.

**Para retomar:** guardá la tabla de lugares, los pares y tus puntos ciegos. Este es un buen lugar para cortar.

## 4. La hora y lo que falta (35 min)

1. **El reloj.** Buscá en `equipo` y en `antes` el paquete que abre la conexión con `romaneo`. ¿Cuántos segundos hay entre las dos horas? ¿Cuál de los dos relojes está mal y cómo lo sabés? Repetí la cuenta con el último paquete de esa conexión: ¿da lo mismo? Anotá en `corregir` cuánto hay que sumarle o restarle a `equipo`, con su signo.
2. Con la hora corregida, ¿qué pasó primero: el primer peso de `balanza` o el intento de `agente` al puerto 5432 de `romaneo`? ¿Qué habrías dicho sin corregir?
3. **Los perdidos.** Mirá los contadores que dejó cada sensor al terminar, con el formato de `tcpdump`:

   ```sh
   cat contadores/antes.txt
   cat contadores/equipo.txt
   ```

   ¿Cuántos paquetes perdió `antes`? **Predecí** en qué conexión.
4. Encontralos. Compará la conexión con `romaneo` en `equipo` y en `antes`, y anotá en `faltan` los números de **`equipo`** que no están en `antes`. Un aviso: en `equipo` hay tres paquetes que tampoco están en `antes` y no se perdieron. ¿Por qué?
5. Comprobá las dos cosas:

   ```sh
   bash check.sh reloj
   ```

6. Si uno de los perdidos hubiera sido el `RST` de `romaneo`, ¿qué habrías contestado en la pregunta 1 mirando solo `antes`? ¿Qué te habría hecho dudar?
7. **Una línea de tiempo.** `trabajo/eventos.txt` trae seis eventos de otro día, anotados por cuatro equipos. Arriba está el mismo paquete visto por `r1` y por `despacho`: el reloj de `despacho` ya no corre igual que en las capturas, así que calculá la diferencia de nuevo. `r1` y `romaneo` tienen bien la hora. `balanza` también, pero escribe la hora local de la oficina sin aclararlo. Anotá la hora UTC de cada evento y el orden, y corré:

   ```sh
   cat trabajo/eventos.txt
   bash check.sh eventos
   ```

Sin Linux ni macOS: **salidas A** para las capturas, **salidas B** para los contadores y **salidas C** para los eventos, que son los de la ronda 7.

**Para retomar:** guardá la corrección, los perdidos y el número de ronda, que está en `trabajo/numero.txt`.

## 5. Qué se guarda (20 min)

Con el par que elegiste, escribí el plan en `trabajo/guardar.txt`. Los pesos son inventados:

| Por día | Flujos | Cabeceras | Contenido |
| --- | --- | --- | --- |
| `antes` | 0,02 GB | 1,5 GB | 25 GB |
| `tunel` | 0,03 GB | 1,6 GB | 25 GB |

Las reglas del caso:

- El disco tiene 30 GB.
- La pregunta 1 se hace para arreglar una falla de la semana: 7 días. La 5, para revisar el mes: 30 días. La 2, la 3 y la 6, para reconstruir un incidente: 180 días.
- Se guarda el registro más chico que contesta la pregunta. Los flujos tienen direcciones, puertos, protocolo, horas, paquetes y bytes, sin flags.
- Ningún registro se guarda más días de los que pide la pregunta que lo justifica.
- Cada renglón dice qué puesto lo lee.

Un renglón se escribe así, con un ejemplo de otra red:

```text
guarda pasillo flujos 15 para 8,9 lee recepcion
```

1. **Predecí** cuántos GB va a ocupar tu plan. Hacé la cuenta.
2. Escribí los renglones y corré `bash check.sh guardar`.
3. ¿Qué pasaría con el disco si guardaras todo en cabeceras? ¿Y qué ganarías si guardaras el contenido de `tunel`?
4. Elegí quién lee cada registro y escribí por qué. Después escribí un uso de esos mismos datos que en la salina **no** se debería permitir.
5. Anotá qué pregunta queda afuera del plan y qué le dirías a quien la necesite.

Sin Linux ni macOS: hacé la cuenta a mano y revisá regla por regla.

**Para retomar:** guardá el plan y la cuenta.

## 6. La mapoteca (25 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Una mapoteca, una biblioteca de mapas, digitaliza planos antiguos. Un router `r` une tres partes: `salas` (`10.4.1.0/24`), con `escaner`, `consulta` y un `agente`; `deposito` (`10.4.2.0/24`), con el servidor `planos` y `copias`; e internet, donde el router sale con la dirección `203.0.113.30`. La oficina está tres horas detrás de UTC. Los datos se escribieron para la clase; no son la salida de un programa.

**A.** El único sensor, `borde`, está en `r`, en el cable de afuera. El reloj de `r` toma la hora por NTP. Anotó, el 20 de noviembre: de 02:10:05 a 02:24:40 UTC, diez conexiones TLS (cifradas) de `203.0.113.30` a `198.51.100.90`, puerto 443, con 1,1 GB de subida. Su contador de paquetes perdidos marca 0.

**B.** El filtro de `r` anota cada conexión nueva que cruza de `salas` a `deposito`: a las 02:05:10 UTC, `agente` abrió una con `planos`. No anotó ninguna otra entre las 02:00 y las 02:30.

**C.** El registro de `planos`, sin zona horaria: «23:08:40 conexión nueva de 10.4.1.30» y «23:09:10 a 23:12:00 lectura de 900 planos por 10.4.1.30». `10.4.1.30` es `agente`. En `planos` se aceptó esa sola conexión en toda la noche.

Este es el informe que te pasan:

1. «Los 1,1 GB los mandó `agente`.»
2. «La lectura de los planos terminó antes de que empezara la subida a internet.»
3. «El contador en 0 prueba que esa noche no hubo tráfico que el sensor no viera.»
4. «Nadie tocó `copias`: no hay ningún registro que la nombre.»
5. «Hay que comprar disco y guardar un año de contenido en `borde`. Si lo hubiéramos tenido, sabríamos qué planos salieron.»
6. «Para saber qué equipo de `salas` le habla a internet hace falta otro lugar, no más disco.»

Entregá:

- un dictamen de cada punto: se sostiene, está equivocado o falta evidencia, y con qué dato (está equivocado si un dato lo contradice; falta evidencia si ningún dato lo decide);
- una línea de tiempo en UTC con la conexión, la lectura y la subida, y la cuenta con la que corregiste el reloj;
- dónde pondrías un segundo sensor, qué registro guardarías ahí, cuánto tiempo, para qué y quién lo leería;
- qué seguiría sin verse con tus dos sensores.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026. Las capturas y los contadores son siempre los mismos, así que en tu máquina tienen que dar igual. Los datos son inventados.

**Salidas A.** `python3 sensor.py mostrar capturas/equipo.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:07:18.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
 2  14:07:21.400  10.7.1.11:51244        10.7.50.10:8443        tcp   SYN         60
 3  14:07:21.419  10.7.50.10:8443        10.7.1.11:51244        tcp   SYN+ACK     60
 4  14:07:21.420  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 5  14:07:21.424  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        362
 6  14:07:21.443  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         52
 7  14:07:21.461  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK       1252
 8  14:07:21.462  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 9  14:07:21.464  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK        912
10  14:07:21.465  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
11  14:07:23.710  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        147
12  14:07:23.732  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         92
13  14:07:23.734  10.7.1.11:51244        10.7.50.10:8443        tcp   FIN+ACK     52
14  14:07:23.753  10.7.50.10:8443        10.7.1.11:51244        tcp   FIN+ACK     52
15  14:07:23.754  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
16  14:07:48.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
17  14:08:18.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
```

`python3 sensor.py mostrar capturas/antes.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  10.7.1.11:51244        10.7.50.10:8443        tcp   SYN         60
 2  14:05:04.019  10.7.50.10:8443        10.7.1.11:51244        tcp   SYN+ACK     60
 3  14:05:04.020  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 4  14:05:04.024  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        362
 5  14:05:04.043  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         52
 6  14:05:04.062  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 7  14:05:04.065  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 8  14:05:06.310  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        147
 9  14:05:06.334  10.7.1.11:51244        10.7.50.10:8443        tcp   FIN+ACK     52
10  14:05:06.353  10.7.50.10:8443        10.7.1.11:51244        tcp   FIN+ACK     52
11  14:05:06.354  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
12  14:05:40.000  10.7.1.30:44310        192.0.2.80:443         tcp   SYN         60
13  14:05:40.031  192.0.2.80:443         10.7.1.30:44310        tcp   SYN+ACK     60
14  14:05:40.032  10.7.1.30:44310        192.0.2.80:443         tcp   ACK         52
15  14:05:40.036  10.7.1.30:44310        192.0.2.80:443         tcp   ACK        569
16  14:05:40.069  192.0.2.80:443         10.7.1.30:44310        tcp   ACK       1352
17  14:05:40.070  10.7.1.30:44310        192.0.2.80:443         tcp   ACK         52
18  14:05:40.110  10.7.1.30:44310        192.0.2.80:443         tcp   ACK        232
19  14:05:40.142  192.0.2.80:443         10.7.1.30:44310        tcp   FIN+ACK     52
20  14:05:40.143  10.7.1.30:44310        192.0.2.80:443         tcp   FIN+ACK     52
21  14:05:40.174  192.0.2.80:443         10.7.1.30:44310        tcp   ACK         52
22  14:05:58.000  10.7.1.30:51877        10.7.50.10:5432        tcp   SYN         60
23  14:05:58.019  10.7.50.10:5432        10.7.1.30:51877        tcp   RST+ACK     40
```

`python3 sensor.py mostrar capturas/despues.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  10.7.9.2:51244         10.7.50.10:8443        tcp   SYN         60
 2  14:05:04.019  10.7.50.10:8443        10.7.9.2:51244         tcp   SYN+ACK     60
 3  14:05:04.020  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
 4  14:05:04.024  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK        362
 5  14:05:04.043  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK         52
 6  14:05:04.061  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK       1252
 7  14:05:04.062  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
 8  14:05:04.064  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK        912
 9  14:05:04.065  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
10  14:05:06.310  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK        147
11  14:05:06.332  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK         92
12  14:05:06.334  10.7.9.2:51244         10.7.50.10:8443        tcp   FIN+ACK     52
13  14:05:06.353  10.7.50.10:8443        10.7.9.2:51244         tcp   FIN+ACK     52
14  14:05:06.354  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
15  14:05:58.000  10.7.9.2:51877         10.7.50.10:5432        tcp   SYN         60
16  14:05:58.019  10.7.50.10:5432        10.7.9.2:51877         tcp   RST+ACK     40
```

`python3 sensor.py mostrar capturas/tunel.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 2  14:05:04.019  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
 3  14:05:04.020  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 4  14:05:04.024  203.0.113.9:51820      198.51.100.40:51820    udp   -          428
 5  14:05:04.043  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
 6  14:05:04.061  198.51.100.40:51820    203.0.113.9:51820      udp   -         1324
 7  14:05:04.062  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 8  14:05:04.064  198.51.100.40:51820    203.0.113.9:51820      udp   -          972
 9  14:05:04.065  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
10  14:05:06.310  203.0.113.9:51820      198.51.100.40:51820    udp   -          220
11  14:05:06.332  198.51.100.40:51820    203.0.113.9:51820      udp   -          156
12  14:05:06.334  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
13  14:05:06.353  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
14  14:05:06.354  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
15  14:05:20.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
16  14:05:21.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
17  14:05:23.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
18  14:05:40.000  203.0.113.9:44310      192.0.2.80:443         tcp   SYN         60
19  14:05:40.031  192.0.2.80:443         203.0.113.9:44310      tcp   SYN+ACK     60
20  14:05:40.032  203.0.113.9:44310      192.0.2.80:443         tcp   ACK         52
21  14:05:40.036  203.0.113.9:44310      192.0.2.80:443         tcp   ACK        569
22  14:05:40.069  192.0.2.80:443         203.0.113.9:44310      tcp   ACK       1352
23  14:05:40.070  203.0.113.9:44310      192.0.2.80:443         tcp   ACK         52
24  14:05:40.110  203.0.113.9:44310      192.0.2.80:443         tcp   ACK        232
25  14:05:40.142  192.0.2.80:443         203.0.113.9:44310      tcp   FIN+ACK     52
26  14:05:40.143  203.0.113.9:44310      192.0.2.80:443         tcp   FIN+ACK     52
27  14:05:40.174  192.0.2.80:443         203.0.113.9:44310      tcp   ACK         52
28  14:05:58.000  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
29  14:05:58.019  198.51.100.40:51820    203.0.113.9:51820      udp   -          108
30  14:06:12.700  198.51.100.150:58810   203.0.113.9:22         tcp   SYN         60
31  14:06:13.700  198.51.100.150:58810   203.0.113.9:22         tcp   SYN         60
```

**Salidas B.** Los contadores de `equipo`:

```text
17 packets captured
17 packets received by filter
0 packets dropped by kernel
```

Los de `antes`:

```text
23 packets captured
26 packets received by filter
3 packets dropped by kernel
```

Los de `despues`:

```text
16 packets captured
16 packets received by filter
0 packets dropped by kernel
```

Los de `tunel`:

```text
31 packets captured
31 packets received by filter
0 packets dropped by kernel
```

**Salidas C.** Los eventos de la ronda 7, que se arma con `bash preparar.sh 7`:

```text
# Ronda 7. Eventos inventados de otro día. El mismo SYN, anotado por dos sensores:
r1        2026-11-19T14:22:30Z
despacho  2026-11-19T14:24:27Z
# Los seis eventos, desordenados: letra, quién lo anotó, la hora como la escribió y qué vio
a  despacho  2026-11-19T14:26:12Z       10.7.1.20 > 10.7.1.11:6100 udp
b  despacho  2026-11-19T14:26:26Z       10.7.1.20 > 10.7.1.11:6100 udp
c  balanza   2026-11-19 11:26:13        pesada 412
d  romaneo   2026-11-19T11:25:08-03:00  10.7.9.2 > 10.7.50.10:8443 POST /romaneos
e  r1        2026-11-19T14:25:46Z       10.7.1.30 > 192.0.2.80:443 SYN
f  r1        2026-11-19T14:23:05Z       10.7.1.30 > 192.0.2.80:443 SYN
```
