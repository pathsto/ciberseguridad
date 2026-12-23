# Solución: dos programas, un puerto y mensajes que se pierden

Las salidas de esta página son reales. Salvo la de macOS, se obtuvieron el 23 de diciembre de 2026 en una máquina de pruebas de GitHub con Ubuntu 24.04, Linux 7.0 y Python 3.12, corriendo estos mismos programas. Donde dice PUERTO o PID va un número que eligió el sistema: cambia en cada corrida. En macOS se probó solo la cocina cerrada, y en Windows, nada.

Tus programas no tienen que ser iguales a estos. Importa qué anotan, qué contestan y cuándo.

## 1. Qué identifica un puerto

- **Por qué no el número de proceso:** solo serviría si un único sistema operativo repartiera los números en todos los equipos. El puerto es un intermediario: el proceso que lo usa puede cambiar.
- **Por qué alcanzan 16 bits:** el número vale dentro de un equipo. Lo que identifica es el par, puerto y equipo.
- **Cómo se conocen:** el servidor lee el puerto del cliente en la cabecera de cada mensaje. El cliente tiene que saber de antes el del servidor, y para eso es fijo.
- **Cola llena:** el mensaje se descarta, y UDP no le pide al que manda que vaya más despacio.

`c3 50` es el puerto de origen, 50000. `4e 27`, el de destino, 20007. `00 13` es 19, el largo total: menos 8 de cabecera, quedan **11 bytes** de datos, los de `a1 2 pizzas`. Con 16 bits, Length llega a 65535: 65527 bytes de datos. En la práctica el límite es menor, porque IP también tiene el suyo.

La respuesta sale del 20007 y va al 50000. `anotado, van 1` ocupa 14 bytes: Length es 22.

## 2. Dos programas que hablan

Las tres veces, el mostrador escribió algo así, con otro puerto y otro número:

```text
envié desde el puerto PUERTO
contestó el puerto 20007: anotado, van 1
```

Y la cocina:

```text
escucho en el puerto 20007
del puerto PUERTO: a1 2 pizzas | anotados: 1
del puerto PUERTO: a1 2 pizzas | anotados: 2
del puerto PUERTO: a1 2 pizzas | anotados: 3
cierro
```

Los tres puertos de origen fueron distintos: cada corrida es otro socket, y el kernel le da uno libre. Podrían coincidir: nada promete que cambien. La última respuesta dice 3, porque la cuenta vive en la cocina.

`ss` mostró esto (con `-H`, que saca los títulos):

```text
UNCONN 0      0      127.0.0.1:20007 0.0.0.0:* users:(("python3",pid=PID,fd=3))
```

El puerto está después de los dos puntos de `127.0.0.1:20007`. El programa está al final, en la columna que agrega `-p`: su nombre, el número de proceso (`pid`) y el del descriptor del socket (`fd`). El nombre es `python3`, no «cocina».

`UNCONN` es «sin conectar»: la cocina recibe de cualquiera. El puerto del mostrador no está: cuando escribís el comando, ese socket ya se cerró.

La segunda cocina no arranca:

```text
OSError: [Errno 98] Address already in use
```

El servidor web sí, y el mostrador sigue recibiendo respuestas de la cocina: TCP y UDP tienen cada uno su 20007. La frase corregida: «en esta máquina, ahora, el puerto UDP 20007 de `127.0.0.1` lo usa la cocina».

## 3. Nadie escucha

```python
# cliente_2.py
import socket
import sys

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    s.connect(("127.0.0.1", puerto))
    try:
        s.send(pedido.encode())
        print("envié desde el puerto", s.getsockname()[1])
        datos = s.recv(1024)
        print("contestó:", datos.decode())
    except TimeoutError:
        print("tiempo agotado: no llegó ninguna respuesta")
    except ConnectionError as error:
        print("rechazado:", error)
```

El envío va adentro del `try` porque el error habla de un envío anterior y aparece en la operación siguiente, que puede ser un `send`. Con un solo envío casi siempre lo muestra `recv`. Con reintentos, un aviso que llegó tarde puede saltar al mandar de nuevo.

| Situación | `cliente_1.py`, sin conectar | `cliente_2.py`, conectado |
| --- | --- | --- |
| La cocina está cerrada | tiempo agotado | rechazado |
| `pierde-pedido`, primer mensaje | tiempo agotado | tiempo agotado |
| `normal` | respuesta | respuesta |

La primera fila, tal como salió. `cliente_1.py`:

```text
envié desde el puerto PUERTO
tiempo agotado: no llegó ninguna respuesta
```

`cliente_2.py`:

```text
envié desde el puerto PUERTO
rechazado: [Errno 111] Connection refused
```

Solo cambia la primera fila. Con `cliente_1.py` no se separa «no hay nadie» de «hay alguien que no contestó». En la máquina de la cocina lo separa `ss -lun`: si el puerto no figura, nadie escucha.

La primera casilla le da la razón al código del kernel: el socket sin conectar no recibió el error. Vale para ese Linux y para `127.0.0.1`. En una prueba en macOS (Darwin 25.4.0, Python 3.14.3), con la cocina cerrada, dio lo mismo: tiempo agotado sin conectar y rechazado conectado, con otro número, `[Errno 61]`. **Si en tu sistema `cliente_1.py` dijo «rechazado», también es un resultado válido:** quiere decir que ese sistema pasa el aviso aunque el socket no esté conectado. Lo que estaría mal es anotar el resultado sin decir en qué sistema fue.

## 4. Pedido perdido, respuesta perdida

```python
# cliente_3.py
import socket
import sys
import time

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(1)
    s.connect(("127.0.0.1", puerto))
    for intento in range(1, 4):
        try:
            s.send(pedido.encode())
            datos = s.recv(1024)
            print(f"intento {intento}: {datos.decode()}")
            sys.exit(0)
        except TimeoutError:
            print(f"intento {intento}: tiempo agotado")
        except ConnectionError:
            print(f"intento {intento}: rechazado")
            time.sleep(1)

print("sin respuesta: no sé si el pedido quedó anotado")
sys.exit(1)
```

```python
# servidor_2.py
import socket
import sys

puerto = int(sys.argv[1])
regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
recibidos = 0
anotados = 0

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("127.0.0.1", puerto))
    s.settimeout(600)
    print("escucho en el puerto", puerto, "| regla:", regla, flush=True)
    try:
        while True:
            datos, origen = s.recvfrom(1024)
            recibidos += 1
            if regla == "pierde-pedido" and recibidos == 1:
                print("hago de cuenta que este pedido no llegó", flush=True)
                continue
            anotados += 1
            print(f"del puerto {origen[1]}: {datos.decode(errors='replace')} | anotados: {anotados}", flush=True)
            if regla == "pierde-respuesta" and recibidos == 1:
                print("hago de cuenta que esta respuesta se perdió", flush=True)
                continue
            s.sendto(f"anotado, van {anotados}".encode(), origen)
    except TimeoutError:
        print("diez minutos sin mensajes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

La regla nueva va **después** de sumar en `anotados`: el pedido se hizo y lo que falta es la respuesta. Antes, sería otra vez `pierde-pedido`.

Con `normal`:

```text
intento 1: anotado, van 1
código de salida: 0
```

Con `pierde-pedido`, el mostrador y la cocina:

```text
intento 1: tiempo agotado
intento 2: anotado, van 1
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-pedido
hago de cuenta que este pedido no llegó
del puerto PUERTO: a1 2 pizzas | anotados: 1
cierro
```

Con `pierde-respuesta`:

```text
intento 1: tiempo agotado
intento 2: anotado, van 2
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-respuesta
del puerto PUERTO: a1 2 pizzas | anotados: 1
hago de cuenta que esta respuesta se perdió
del puerto PUERTO: a1 2 pizzas | anotados: 2
cierro
```

El renglón «código de salida» lo agregó la prueba; vos lo ves con `echo $?`.

En esta prueba, el número sí delata la copia: dice 2, la cocina arrancó de cero y hay un único cliente. El paso 6 muestra que esa pista no alcanza.

Con 3 segundos de espera, `pierde-respuesta` da lo mismo que con 1: la respuesta no llega nunca y el pedido se anota dos veces. Una espera más larga ayuda si la respuesta está **demorada**, no si está perdida.

Con `pierde-pedido` y otro mostrador que manda `b7` durante la espera, `cliente_3.py` escribió:

```text
intento 1: tiempo agotado
intento 2: anotado, van 2
código de salida: 0
```

Y la cocina:

```text
escucho en el puerto 20007 | regla: pierde-pedido
hago de cuenta que este pedido no llegó
del puerto PUERTO: b7 1 empanada | anotados: 1
del puerto PUERTO: a1 2 pizzas | anotados: 2
cierro
```

Las dos corridas muestran lo mismo en el mostrador, renglón por renglón. En una, `a1` se anotó dos veces; en la otra, una, y el otro pedido era `b7`. **El número no dice qué se perdió.**

Con la cocina cerrada:

```text
intento 1: rechazado
intento 2: rechazado
intento 3: rechazado
sin respuesta: no sé si el pedido quedó anotado
código de salida: 1
```

Acá sabés más de lo que el programa dice: hubo un rechazo por cada envío, así que ninguno encontró a la cocina. Con «tiempo agotado» en uno solo de los tres, ya no podrías decirlo: ese pudo haberse anotado.

## 5. Sin ayuda: el servidor que recuerda

```python
# servidor_3.py
import socket
import sys

puerto = int(sys.argv[1])
regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
recibidos = 0
respuestas = {}

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("127.0.0.1", puerto))
    s.settimeout(600)
    print("escucho en el puerto", puerto, "| regla:", regla, flush=True)
    try:
        while True:
            datos, origen = s.recvfrom(1024)
            recibidos += 1
            if regla == "pierde-pedido" and recibidos == 1:
                print("hago de cuenta que este pedido no llegó", flush=True)
                continue
            ident, _, pedido = datos.decode(errors="replace").partition(" ")
            if ident in respuestas:
                print(f"del puerto {origen[1]}: {ident} repetido, no lo anoto de nuevo", flush=True)
            else:
                respuestas[ident] = f"anotado {ident}, van {len(respuestas) + 1}"
                print(f"del puerto {origen[1]}: {ident} {pedido} | anotados: {len(respuestas)}", flush=True)
            if regla == "pierde-respuesta" and recibidos == 1:
                print("hago de cuenta que esta respuesta se perdió", flush=True)
                continue
            s.sendto(respuestas[ident].encode(), origen)
    except TimeoutError:
        print("diez minutos sin mensajes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

`cliente_3.py` ya cumple porque manda el mismo mensaje en los tres intentos, con el mismo identificador. Si lo generara adentro del `for`, cada intento sería un pedido nuevo.

Con `pierde-respuesta`:

```text
intento 1: tiempo agotado
intento 2: anotado a1, van 1
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-respuesta
del puerto PUERTO: a1 2 pizzas | anotados: 1
hago de cuenta que esta respuesta se perdió
del puerto PUERTO: a1 repetido, no lo anoto de nuevo
cierro
```

Hay un solo pedido anotado y el cliente igual recibe su respuesta. Si guardaste solo los identificadores y contestás el total del momento, también evitás la copia. Pero si entre los dos intentos entró otro pedido, la segunda respuesta dice un número distinto del que le tocó. El verificador acepta las dos formas. Lo que no alcanza es recordar solo el último identificador: si entra otro pedido en el medio, el reintento parece nuevo. Este diccionario crece sin límite. Un servidor de verdad tiene que decidir cuánto recuerda.

## 6. Sin ayuda: el riego del vivero

| Decisión de la encargada | Quería | Se ordenó | Por qué |
| --- | --- | --- | --- |
| Primera (`r1`) | 5 | 5 | Se perdió o se demoró la respuesta; el identificador evitó la copia |
| Segunda (`r2`) | 5 | 5 | Sin fallas |
| Tercera (`r3` y `r4`) | 5 | 10 | Al reabrir la aplicación se creó otro identificador |
| Cuarta (`r5`) | 5 | 5, y 10 después de las 08:32 | El controlador aceptó la orden a las 08:30:00; el reinicio borró la memoria |

Hasta las 08:31 el controlador ordenó **25 minutos**. Si atiende el intento de las 08:32, `r5` le parece nuevo: **30 minutos** ordenados, contra 20 que se querían.

No son minutos de agua. A las 08:31 la orden de `r5` llevaba un minuto, y el programa se había caído un segundo después de aceptarla: los registros no dicen si la válvula siguió abierta. Si contaste el tiempo transcurrido, hasta 21 minutos, también está bien, siempre que lo hayas aclarado.

**La nota de las 08:30:02 está equivocada.** El rechazo dice que un envío no se entregó. No alcanza al primer intento, que terminó en silencio y ya había sido aceptado: está en el registro del controlador, a las 08:30:00. «Rechazado» invita a leer «no se hizo», y eso valdría si cada intento, desde el primero, hubiera tenido su rechazo. Tampoco se puede afirmar lo contrario, que el agua salió: consta la orden.

**Qué cambiar:**

- **Guardar el identificador en el teléfono** hasta tener respuesta, y usar el mismo al reabrir. Arregla `r3` y `r4`. No arregla el reinicio del controlador.
- **Guardar los identificadores del controlador en el disco**, antes de regar. Arregla `r5`. Queda un caso: si se corta entre guardar y regar, no riega, y recuerda que sí.
- **Cambiar el mensaje** por `regar hasta 08:35`. Repetirlo da lo mismo, aunque se olvide todo, y un reintento de las 08:36 no riega. Necesita relojes en hora, y una copia vieja que llegue tarde puede pisar una orden más nueva.

Cualquiera de los tres sirve si dijiste qué falla queda. **Comparar el texto no sirve:** `r1` y `r2` dicen lo mismo y son dos decisiones distintas. Mirar el puerto tampoco: `r1` y `r2` salieron del mismo, y `r3` y `r4`, que eran una sola decisión, de dos.

**Qué no se puede saber:** si la respuesta de las 08:00:00 se perdió o llegó tarde, por qué se cerró el programa, ni si el agua salió de verdad. El registro del controlador dice que dio la orden.
