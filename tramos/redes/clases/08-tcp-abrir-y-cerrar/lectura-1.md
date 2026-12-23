# Los dos lados se ponen de acuerdo

## Un socket que sí tiene otra punta

Dos recordatorios de la clase 7. Un **socket** es un objeto que el kernel guarda y por el que un programa manda y recibe; una dirección y un puerto dicen a qué socket va cada mensaje. Con UDP, nadie avisa que algo llegó, ni que falta, ni que sobra.

TCP (*Transmission Control Protocol*) agrega esa cuenta. Para llevarla, los dos kernels tienen que recordar algo el uno del otro. Eso que recuerdan, entre dos pares de dirección y puerto, es una **conexión**. No es un cable ni un camino reservado: los routers del medio no necesitan saber que existe.

## Cada byte tiene un número

TCP numera los **bytes**, no los mensajes. Cada paquete lleva un **segmento** (*segment*): una cabecera TCP y, a veces, datos. De esa cabecera, hoy importan tres cosas:

- **Sequence Number** (`seq`): el número del primer byte que trae este segmento.
- **Acknowledgment Number** (`ack`): el número del **próximo** byte que espera quien lo manda. Decir `ack 1010` es decir «tengo todo hasta el 1009».
- **Los flags**, señales de un bit. `SYN`: quiero empezar. `ACK`: el campo `ack` vale. `FIN`: no voy a mandar más. `RST`: esto no va, se corta acá.

Hay dos cuentas independientes, una por cada sentido. Los números de un lado no tienen nada que ver con los del otro.

## Un caso resuelto: la radio

Caso ficticio. En una radio comunitaria, el programa del **estudio** le pregunta al de la **fonoteca** si un disco está disponible. El estudio elige empezar en 1000 y la fonoteca, en 5000.

| n | De | Tipo | `seq` | `ack` | Datos |
| --- | --- | --- | --- | --- | --- |
| 1 | estudio | SYN | 1000 | - | 0 |
| 2 | fonoteca | SYN+ACK | 5000 | 1001 | 0 |
| 3 | estudio | ACK | 1001 | 5001 | 0 |
| 4 | estudio | datos: `disco 312` | 1001 | 5001 | 9 |
| 5 | fonoteca | ACK | 5001 | 1010 | 0 |
| 6 | fonoteca | datos: `disponible` | 5001 | 1010 | 10 |
| 7 | estudio | ACK | 1010 | 5011 | 0 |

Los tres primeros son la apertura, el *three-way handshake*:

1. **SYN.** El estudio dice «mi cuenta empieza en 1000». Todavía no hay nada que confirmar: es el único segmento sin `ack`.
2. **SYN+ACK.** La fonoteca confirma y dice dónde empieza la suya. Contesta 1001, y no 1000, porque **el SYN ocupa un número**, aunque no lleve datos. Así se puede confirmar como si fuera un byte.
3. **ACK.** El estudio confirma el SYN de la fonoteca. Este segmento no ocupa ningún número: por eso el 4 vuelve a decir `seq 1001`.

Después, la cuenta es sumar. El 4 trae 9 bytes, del 1001 al 1009, y la fonoteca espera el 1010. Para comprobarla: 1000 + 1 del SYN + 9 de datos = 1010.

Los números iniciales no arrancan en cero. Si dos conexiones seguidas usan las mismas direcciones y puertos, un segmento viejo y demorado de la primera podría pasar por uno de la segunda. Empezar en otro lugar cada vez lo hace mucho más difícil.

Vas a ver esto mismo escrito por `tcpdump`, con una letra por flag y un punto por el ACK: `[S]`, `[S.]` y `[.]` son la apertura; `[P.]`, datos; `[F.]`, el FIN; `[R.]`, un RST con ACK. Desde el tercer segmento, `tcpdump` resta el número inicial y muestra cuentas que arrancan en 1. Con `-S` muestra los de verdad.

## Quién contesta: el kernel

En Python, la fonoteca hace tres cosas y el estudio, una:

```python
escucha.bind(("127.0.0.1", 20008))    # fonoteca: este es mi puerto
escucha.listen()                      # fonoteca: acepto conexiones acá
conexion, origen = escucha.accept()   # fonoteca: dame la próxima

s.connect(("127.0.0.1", 20008))       # estudio: abrí una conexión
```

Los tres segmentos los mandan los **kernels**. `listen` le dice al kernel de la fonoteca que puede contestar SYN en ese puerto. Cuando la apertura termina, deja la conexión en una cola. `accept` saca una de esa cola: **no participa de la apertura**.

De ahí sale algo que conviene recordar: que `connect` termine bien prueba que el kernel del otro lado completó la apertura. No prueba que el programa la haya visto. Puede estar trabado y no llamar nunca a `accept`.

`accept` devuelve un socket **nuevo**, para hablar con ese cliente. El que escucha sigue escuchando. Muchos clientes comparten el puerto 20008 sin mezclarse, porque el kernel distingue cada conexión por cuatro datos: dirección y puerto de un lado, dirección y puerto del otro.

`ss -tan` muestra el **estado** de cada extremo: `LISTEN`, el socket que espera; `ESTAB`, una conexión abierta. En `SYN-SENT` está quien mandó el primer SYN y espera. En `SYN-RECV`, quien ya contestó y espera el tercer segmento.

> **Fuente:** la apertura, por qué se confirma el número siguiente y por qué el inicial cambia, de los §§5.2.2 y 5.2.3 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), de Larry Peterson y Bruce Davie. Que SYN y FIN ocupan un número y qué quiere decir cada estado, de los §§3.4 y 3.3.2 del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). La cola de conexiones ya abiertas, de [listen(2)](https://man7.org/linux/man-pages/man2/listen.2.html). Las letras de los flags y `-S`, de [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Los nombres que usa `ss`, de [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html). Solo se enlazan. El caso es propio y sus números los comprobó `tcp.py`, el programa del laboratorio.
