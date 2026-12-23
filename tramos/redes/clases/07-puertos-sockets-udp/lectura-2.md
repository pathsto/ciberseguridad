# Silencio o rechazo

## Mandar no es entregar

El cliente termina `sendto` sin error. ¿Qué prueba eso? Que el sistema aceptó el datagrama para enviarlo. No dice que haya llegado, ni que haya alguien del otro lado: UDP no avisa que algo llegó. Todo lo que el cliente puede saber le llega después, y puede no llegar nada.

## Quién dice «acá no hay nadie»

Supongamos que el datagrama llega al equipo, pero ningún socket UDP tiene ese puerto. El programa no puede contestar, porque no hay programa. Quien puede contestar es el **kernel** de ese equipo, con un mensaje de otro protocolo.

Ese protocolo es ICMP: lo usan los equipos para avisar que un paquete no se pudo entregar. El aviso se llama *Port Unreachable* (puerto inalcanzable), y trae el comienzo del datagrama que lo causó. Con eso, el kernel del cliente busca de qué socket había salido.

El estándar dice que el equipo **debería** mandarlo, no que siempre lo haga. Además, un equipo de filtrado puede descartar esos avisos en el camino. También puede mandar uno él, para frenar un mensaje, aunque el programa esté abierto. Por eso se recomienda no depender de ellos. Si el aviso no llega, el cliente ve lo mismo que con cualquier otra falla: silencio.

## El kernel recibió el aviso: ¿se entera el programa?

Depende del sistema y del socket.

Un socket UDP puede quedar **conectado**. La palabra confunde: `connect` en un socket UDP no manda nada ni acuerda nada con la otra parte. Solo anota, en tu propio kernel, con qué dirección y puerto va a hablar ese socket. Desde ahí:

- `send` y `recv` no necesitan la dirección;
- el socket recibe solo lo que viene de ese destino;
- en Linux, un *Port Unreachable* de ese destino se convierte en un error para el programa. Python lo muestra como `ConnectionRefusedError`: «conexión rechazada», aunque no había conexión.

¿Y si el socket no está conectado, como el de `cliente_1.py`? En Linux, el kernel recibe el aviso y no se lo pasa al programa. Otros sistemas pueden hacer otra cosa. La documentación de Windows dice que `recvfrom` puede fallar con un error, `WSAECONNRESET`, si un envío anterior produjo un *Port Unreachable*, y no lo limita a los sockets conectados.

El error tampoco llega en el momento del envío. Aparece en una operación **posterior** del mismo socket: en el `recv` que sigue o en el próximo `send`. Habla de algo que ya habías mandado, y no dice de cuál de tus envíos se trata.

Ojo con la página de manual udp(7) de Linux: dice que los errores se pasan aunque el socket no esté conectado. El código del kernel hace lo que contamos arriba, salvo que el programa pida esos avisos con una opción, `IP_RECVERR`. ¿A cuál creerle? En la práctica lo vas a comprobar.

## Para completar: el cliente conectado

`cliente_2.py` es `cliente_1.py` con un socket conectado. Faltan tres partes:

```python
# cliente_2.py, para completar
import socket
import sys

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    ____                          # anotar el destino
    try:
        ____                      # mandar el pedido, sin repetir la dirección
        print("envié desde el puerto", s.getsockname()[1])
        datos = ____              # recibir, sin pedir el origen
        print("contestó:", datos.decode())
    except TimeoutError:
        print("tiempo agotado: no llegó ninguna respuesta")
    except ConnectionError as error:
        print("rechazado:", error)
```

El envío quedó adentro del `try`. ¿Por qué hace falta acá, si en `cliente_1.py` estaba afuera? Escribí la razón: la vas a usar cuando el cliente mande más de una vez.

## Qué prueba cada resultado

| El cliente ve | Qué sostiene | Qué no sostiene |
| --- | --- | --- |
| Una respuesta | Que algo contestó desde esa dirección y ese puerto | Qué programa era |
| Rechazo | Que llegó un aviso: un envío anterior no se entregó | Que el programa esté cerrado, que siga así ahora o que ningún envío haya llegado |
| Tiempo agotado | Que en ese plazo no llegó nada | Cuál fue la causa |

La última fila es la que más se lee mal. Detrás del mismo silencio puede haber un pedido perdido, una respuesta perdida, un programa lento o trabado, un aviso filtrado o, en Linux, un socket sin conectar que no se enteró del rechazo.

> **Fuente:** el aviso, de «Destination Unreachable» en [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); que el equipo debería mandarlo y que UDP tiene que pasar los errores a la aplicación, de §§4.1.3.1 y 4.1.3.3 de [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html); que se filtra y no conviene depender de él, de §5.2 de [RFC 8085](https://www.rfc-editor.org/rfc/rfc8085.html); que un filtrado puede mandar el mismo aviso, de la acción `REJECT` en [iptables-extensions(8)](https://manpages.debian.org/trixie/iptables/iptables-extensions.8.en.html). Qué hace `connect`, de [connect(2)](https://man7.org/linux/man-pages/man2/connect.2.html). Lo que dice el manual, de [udp(7)](https://man7.org/linux/man-pages/man7/udp.7.html), y lo que hace el kernel, de la función `__udp4_lib_err` en [net/ipv4/udp.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/udp.c), versión 6.12. El caso de Windows, de [recvfrom](https://learn.microsoft.com/en-us/windows/win32/api/winsock/nf-winsock-recvfrom). Solo se enlazan. El programa y la tabla son propios.
