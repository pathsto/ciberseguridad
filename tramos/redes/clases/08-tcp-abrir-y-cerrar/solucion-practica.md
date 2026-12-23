# Solución: abrir, cerrar y quedarse esperando

Las salidas de `ss`, de las consolas y de los programas son reales: las sacó el CI del repo el 23 de diciembre de 2026, en Ubuntu 24.04 con Linux 7.0.0-1018-aws y Python 3.12.3, y `probar.sh` las compara en cada corrida. Donde dice PUERTO, PID o SEGUNDOS va un número que cambia en cada corrida. Los espacios y el orden de los renglones de `ss` también pueden variar. Las tablas de las partes 2 y 6 las calculó `tcp.py`: no son capturas. El laboratorio con namespaces no se corrió.

## 1. El cierre en la fuente

1. Acuerdan **desde qué número arranca cada uno**. Cada lado confirma uno más porque ese campo dice cuál es el próximo número que espera, y con eso da por recibidos todos los anteriores.
2. **Sí.** El estudio ya está en `ESTAB` y puede mandar datos. Cada segmento de datos lleva también el `ack`, así que el primero que llegue hace el trabajo del que se perdió.
3. El que cierra primero: `FIN_WAIT_1`, `FIN_WAIT_2`, `TIME_WAIT`, `CLOSED`. El otro: `CLOSE_WAIT`, `LAST_ACK`, `CLOSED`. `ss` los escribe con guiones.
4. Que un FIN repetido y demorado de esta conexión cierre otra nueva, abierta entre los mismos puertos. La espera del libro es 2 × 120 = 240 segundos.

## 2. Los números, a mano

```text
n  de        a         tipo     seq    ack    datos
 1  estudio   fonoteca  SYN      7300   -      0
 2  fonoteca  estudio   SYN+ACK  42000  7301   0
 3  estudio   fonoteca  ACK      7301   42001  0
 4  estudio   fonoteca  datos    7301   42001  25
 5  fonoteca  estudio   ACK      42001  7326   0
 6  fonoteca  estudio   datos    42001  7326   300
 7  estudio   fonoteca  ACK      7326   42301  0
 8  fonoteca  estudio   FIN+ACK  42301  7326   0
 9  estudio   fonoteca  ACK      7326   42302  0
10  estudio   fonoteca  datos    7326   42302  12
11  fonoteca  estudio   ACK      42302  7338   0
12  estudio   fonoteca  FIN+ACK  7338   42302  0
13  fonoteca  estudio   ACK      42302  7339   0

Estado de cada extremo cuando el segmento ya llegó:
 n  estudio     fonoteca
 1  SYN-SENT    SYN-RECV
 2  ESTAB       SYN-RECV
 3  ESTAB       ESTAB
 4  ESTAB       ESTAB
 5  ESTAB       ESTAB
 6  ESTAB       ESTAB
 7  ESTAB       ESTAB
 8  CLOSE-WAIT  FIN-WAIT-1
 9  CLOSE-WAIT  FIN-WAIT-2
10  CLOSE-WAIT  FIN-WAIT-2
11  CLOSE-WAIT  FIN-WAIT-2
12  LAST-ACK    TIME-WAIT
13  (nada)      TIME-WAIT

Calculado por un programa: no es una captura.
```

**La suma.** El estudio ocupó 1 + 25 + 12 + 1 = 39 números: 7300 + 39 = 7339, el último `ack` que recibió. La fonoteca, 1 + 300 + 1 = 302: 42000 + 302 = 42302, el que confirma su FIN y el que se repite desde ahí.

Fijate en el segmento 10: la fonoteca ya cerró y el estudio sigue mandando. Es válido: cada sentido se cierra aparte. Como la fonoteca cerró primero, el `TIME-WAIT` es suyo.

Con `tcpdump`: `[S]`, `[S.]`, `[.]` y, para el 8, `[F.]`. El FIN lleva punto porque también trae un `ack`.

**Si te dio uno de menos,** casi siempre es el SYN o el FIN sin contar. Si te dio uno de más, sumaste uno por un ACK, que no ocupa ninguno.

## 3. Abrir, de a una línea

La fonoteca escucha y nadie se conectó:

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 0      128        127.0.0.1:20008      0.0.0.0:*    users:(("python3",pid=PID,fd=3))
```

El estudio se conecta y manda su pedido. **`connect` y `sendall` terminan bien**, aunque la fonoteca no llamó a `accept`. Lo único que aparece en la consola es la dirección y el puerto que le tocaron:

```text
('127.0.0.1', PUERTO)
```

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 1      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
ESTAB  9      0          127.0.0.1:20008    127.0.0.1:PUERTO
ESTAB  0      0          127.0.0.1:PUERTO    127.0.0.1:20008 users:(("python3",pid=PID,fd=3))
```

- El renglón con el puerto local 20008 y estado `ESTAB` es el extremo de la fonoteca. El otro `ESTAB`, el del estudio.
- **El 1 de `Recv-Q` en `LISTEN`** es la cantidad de conexiones abiertas que esperan un `accept`. **El 9** son los bytes de `disco 312`, que llegaron y nadie leyó. La misma columna cuenta dos cosas distintas según el estado.
- Al extremo de la fonoteca le falta el programa: hasta el `accept`, esa conexión es solo del kernel.

La fonoteca atiende. La primera línea es `origen`: la misma dirección y el mismo puerto que dio `s.getsockname()`. La segunda, lo que trajo `recv`:

```text
('127.0.0.1', PUERTO)
b'disco 312'
```

El estudio lee la respuesta:

```text
b'disponible'
```

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
ESTAB  0      0          127.0.0.1:20008    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
ESTAB  0      0          127.0.0.1:PUERTO    127.0.0.1:20008 users:(("python3",pid=PID,fd=3))
```

Las dos colas quedaron en cero y ahora las dos puntas tienen dueño.

**Rechazada**, sin demora:

```text
ConnectionRefusedError: [Errno 111] Connection refused
```

`mirar 20009` muestra lo mismo antes y después:

```text
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
```

Solo los títulos. Un intento rechazado no deja ninguna conexión.

La frase: que `connect` termine bien prueba que el kernel del otro lado completó la apertura en ese puerto, y no prueba que el programa la haya atendido ni que vaya a contestar.

## 4. Cerrar, primero uno y después el otro

Cerró el estudio:

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20008    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
```

El estudio espera el FIN de la fonoteca. La fonoteca espera a su programa. El renglón del estudio ya no tiene programa: lo cerró, y el que se ocupa es el kernel.

**El 1 de `Recv-Q`** no es un byte de datos: es el número del FIN. Llegó y está confirmado, pero el programa todavía no se enteró. El `recv` que devuelve cero bytes lo descuenta.

`recv` devolvió cero bytes: el estudio no va a mandar más.

```text
b''
```

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
```

Queda un `TIME-WAIT`, y es **del estudio**: el puerto local es el que le dio el sistema. El de la fonoteca desapareció. El reloj arranca en unos 60 segundos:

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008 timer:(timewait,SEGUNDOSsec,0)
```

**El primer reinicio anda.** `fonoteca 4` no muestra ningún error: el `TIME-WAIT` tiene el puerto del estudio, no el 20008.

Con la segunda conexión, la fonoteca lee el pedido, contesta y cierra. En el estudio, el primer `recv` trae la respuesta y el segundo, el cierre:

```text
b'disco 7'
```

```text
b'prestado'
b''
```

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
TIME-WAIT 0      0          127.0.0.1:20008    127.0.0.1:PUERTO
```

Hay dos `TIME-WAIT`: el de la primera conexión, que todavía espera, y el nuevo, que tiene el **20008** como puerto local. Por eso el mismo `fonoteca 4` falla en el `bind`:

```text
OSError: [Errno 98] Address already in use
```

Lo que cambió no es el programa ni el tiempo que esperaste: es **quién cerró primero**.

**Agregar `SO_REUSEADDR` ahí no alcanza.** `fonoteca 6` da el mismo error, porque el `TIME-WAIT` lo dejó un socket que no la había pedido:

```text
OSError: [Errno 98] Address already in use
```

Cuando ese `TIME-WAIT` se va, `fonoteca 6` anda. Con el servidor que ya tiene la opción se repite la prueba, y la fonoteca vuelve a quedar en `TIME-WAIT`:

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:20008    127.0.0.1:PUERTO
```

Ahora `fonoteca 6` no muestra ningún error, con el `TIME-WAIT` todavía ahí. Cerró primero la misma, en el mismo puerto: lo único distinto es que **el socket de antes también había pedido la opción**. Por eso conviene que un servidor la pida siempre, y no recién cuando falla.

**Los segundos.** En esta prueba, `fonoteca 6` empezó a andar a los 63 segundos del cierre, probando cada poco más de un segundo. Linux usa 60, un valor fijo de su código. El RFC pide el doble de lo que un segmento puede sobrevivir en la red, y toma esa vida como dos minutos: son cuatro. El libro da la misma cuenta. Linux espera menos: libera antes los puertos y deja menos margen para un segmento muy demorado. Para saber cuánto espera tu máquina, cuenta lo que viste.

## 5. Un `CLOSE-WAIT` que no se va

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20010      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=5))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=6))
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
```

Tres pares. Los clientes cerraron: sus extremos están en `FIN-WAIT-2`. Los del servidor, en `CLOSE-WAIT`, con el PID de `servidor_1.py`; el 1 de `Recv-Q` es otra vez el FIN. Es él quien tiene que cerrar.

Después de un minuto:

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20010      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=5))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=6))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
```

Los `FIN-WAIT-2` se fueron: Linux no espera para siempre un FIN en una conexión que ya no es de ningún programa. Los `CLOSE-WAIT` siguen. Después de un año habría uno por cada cliente, salvo que antes el proceso llegue a su máximo de descriptores, y ahí deja de atender. La causa está en la lista `conexiones`: el programa guarda cada una y no la cierra nunca.

El servidor escribió esto, y nada delata la falla:

```text
escucho en el puerto 20010
pedido: disco 312
pedido: disco 312
pedido: disco 312
cierro
```

Al cerrar el programa, el kernel cierra sus sockets y los `CLOSE-WAIT` desaparecen. **Reiniciar cada noche** borra las conexiones acumuladas. No arregla la falla: a la mañana vuelven a juntarse, y un día con más clientes puede llegar al máximo antes de la noche.

El arreglo:

```python
# servidor_2.py
import socket
import sys

puerto = int(sys.argv[1])

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as escucha:
    escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    escucha.bind(("127.0.0.1", puerto))
    escucha.listen()
    escucha.settimeout(600)
    print("escucho en el puerto", puerto, flush=True)
    try:
        while True:
            conexion, origen = escucha.accept()
            with conexion:
                conexion.settimeout(5)
                try:
                    pedido = conexion.recv(100)
                    if pedido:
                        conexion.sendall(b"disponible")
                    print("pedido:", pedido.decode(errors="replace"), flush=True)
                except OSError as error:
                    print("un cliente falló:", error, flush=True)
    except TimeoutError:
        print("diez minutos sin clientes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

`with conexion:` la cierra al salir del bloque, haya salido bien o no. También vale `conexion.close()` en un `finally`, o esperar un `recv` vacío y cerrar después.

Con los mismos tres clientes, `mirar 20010` muestra el `LISTEN` y ningún `CLOSE-WAIT`. También hay conexiones en `TIME-WAIT`. Con este arreglo hay una carrera: el servidor cierra apenas contesta y el cliente, apenas lee. Si uno llega antes, queda un `TIME-WAIT` de su lado. Si los dos FIN se cruzan, quedan dos, uno en cada punta. Con tres clientes podés ver entre tres y seis, y todos esos resultados son correctos: en una corrida del CI hubo tres y en otra, cinco. El verificador dice:

```text
bien  pedido 1: contesta «disponible»
bien  pedido 1: cierra su lado después de que el cliente cerró
bien  pedido 2: contesta «disponible»
bien  pedido 2: cierra su lado después de que el cliente cerró
bien  pedido 3: contesta «disponible»
bien  pedido 3: cierra su lado después de que el cliente cerró
bien  un cliente que se conecta y no pide nada: también cierra, cuando se cansa de esperar
bien  un cliente que se va sin pedir nada: también cierra
bien  después de esos tres, sigue atendiendo
Todo bien. Esto no comprueba tu explicación.
```

**Tres arreglos que no alcanzan:**

- **Cerrar solo después de `sendall`.** Anda con tus tres clientes. Con uno que se conecta y no pide nada, `recv` falla a los cinco segundos, el programa salta al `except` y esa conexión no se cierra.
- **Cerrar adentro del `if pedido`.** Si el cliente se conecta y se va, `recv` devuelve cero bytes, no hay pedido y nadie cierra.
- **Borrar la lista y nada más.** Python cierra el socket cuando ya nadie lo nombra, y `conexion` lo sigue nombrando hasta el próximo `accept`. Queda siempre uno sin cerrar.

## 6. La que queda sin respuesta

En `sin-vuelta.txt` falta la línea `ruta 0.0.0.0/0 via 192.168.40.1` de la fonoteca.

| Red | 20008, abierto | 20009, cerrado |
| --- | --- | --- |
| `completa.txt` | Aceptada. `ESTAB` en los dos | Rechazada, enseguida. No queda nada |
| `sin-vuelta.txt` | Silencio. `SYN-SENT`; en la fonoteca, solo `LISTEN` | Silencio: el RST tampoco sale. `SYN-SENT` |
| `dos-routers.txt` | Silencio. `SYN-SENT`; en la fonoteca, `SYN-RECV`, que puede irse | Silencio: el RST se corta en r2. `SYN-SENT` |
| `sin-ida.txt` | Silencio, o un error de ruta si r1 avisa. En la fonoteca, solo `LISTEN` | Igual |

Las dos que más se confunden, tal como las calculó el programa:

```text
SYN      estudio -> r1 -> fonoteca: llega
SYN+ACK  fonoteca: se corta, fonoteca no tiene una ruta que sirva hacia 192.168.30.20

El programa de estudio ve: silencio hasta el timeout
ss en estudio: SYN-SENT mientras espera
ss en fonoteca: LISTEN y nada más: sin ruta para contestar, Linux no guarda el intento
```

```text
SYN      estudio -> r1 -> r2 -> fonoteca: llega
SYN+ACK  fonoteca -> r2: se corta, r2 no tiene una ruta que sirva hacia 192.168.30.20

El programa de estudio ve: silencio hasta el timeout
ss en estudio: SYN-SENT mientras espera
ss en fonoteca: LISTEN y SYN-RECV; este último puede irse si le llega un aviso de que no hay ruta
```

**Seis de los ocho** pueden verse igual desde el estudio. Una captura en la interfaz de la fonoteca separa las redes:

- no entra ningún SYN: `sin-ida`;
- entra el SYN y no sale nada: `sin-vuelta`;
- entra el SYN y sale un SYN+ACK o un RST: `dos-routers`. Y cuál de los dos sale dice si el puerto está abierto.

En `sin-ida` y en `sin-vuelta`, la captura no muestra si hay alguien en el puerto. Eso lo dice `ss` en la fonoteca, con el `LISTEN`.

**Las reparaciones:**

- `sin-vuelta`: en la fonoteca, `ruta 0.0.0.0/0 via 192.168.40.1`. También vale solo hacia `192.168.30.0/24`.
- `dos-routers`: en r2, `ruta 192.168.30.0/24 via 10.40.0.1`.
- `sin-ida`: en r1, `ruta 192.168.40.0/24 via 10.40.0.2`.

Probar también el 20009 sirve porque un rechazo **ya prueba la ida y la vuelta**. Si después de reparar da «rechazada» en el cerrado y silencio en el abierto, el problema que queda no es una ruta.

**Con `rp_filter`,** el SYN se descartaría al entrar, antes de llegar a TCP. En el estudio se ve lo mismo: silencio. La reparación también es la misma, porque agregar la ruta cumple las dos condiciones.

**En la máquina virtual** no hay una salida con la que comparar. Si la captura muestra entrar el SYN y no salir nada, coincide con lo calculado. Con la ruta agregada se espera una apertura completa en el 20008 y, en el 20009, un `[S]` seguido de un `[R.]`.

## 7. Sin ayuda: el club que no toma reservas

**1. No se sostiene.** `TIME-WAIT` es la espera normal de quien cerró primero. Con unas 30 conexiones por minuto y una espera de 60 segundos, tiene que haber unas 30. Y no crece: 29 a las tres horas. `cartelera` cierra bien.

**2. Es al revés.** `CLOSE-WAIT` en `reservas` quiere decir que el FIN de `cartelera` llegó y que el programa de `reservas` no cerró.

**3. No se sostiene.** A la misma hora, `cartelera` se conecta sin problema: `reservas` no está lleno. Y el 8444, donde no hay ningún programa, también da timeout desde `porteria`. Un programa saturado no explica eso.

**4. No resuelve ninguna.** Borra los `CLOSE-WAIT` acumulados, que vuelven, y no cambia nada para `porteria`.

**Cuántas quedan sin cerrar.** De 09:00 a 10:00 se sumaron 60, y otras 60 en la hora siguiente: **una por minuto, de 30**. Los otros números coinciden: 29 en `TIME-WAIT` son las que cerraron bien en el último minuto, y la que está en `FIN-WAIT-2` es la del último minuto que `reservas` no cerró. Entonces el programa casi siempre cierra: la falla está en un camino que se usa poco, como un error o un pedido raro. Es lo que hay que buscar en su código.

**`porteria`.** El `SYN-RECV` prueba que su SYN llegó y que `reservas` tenía una ruta para contestar: la ida anda y el SYN+ACK salió. Está en duda **la vuelta, después de `reservas`**. El rechazo del 8444, que `cartelera` ve y `porteria` no, dice lo mismo: el RST tampoco vuelve. Ahora miraría las tablas de los routers hacia la red de `porteria` y una captura en su interfaz, para ver si llega el SYN+ACK.

**Qué me haría cambiar de idea:**

- Sobre los `CLOSE-WAIT`: que aparezcan con otra dirección en la otra punta. Entonces la falla no estaría en los pedidos de `cartelera`. O que `ss -p` los muestre de otro programa.
- Sobre `porteria`: que una captura en su interfaz muestre llegar el SYN+ACK. Entonces la vuelta anda hasta ahí y el problema está en `porteria`, por ejemplo un filtro propio que descarta lo que entra. Que se pierda el tercer segmento no lo explica: con el SYN+ACK aceptado, `connect` ya habría terminado bien.

**Qué no se puede saber:** qué pedido hace que `reservas` no cierre, en qué equipo se corta la vuelta, ni si es por una ruta que falta o por un filtro en el camino del otro edificio. El caso solo descarta los filtros en la red de `cartelera`.
