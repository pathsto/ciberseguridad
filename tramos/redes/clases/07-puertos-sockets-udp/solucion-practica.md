# Solución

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
