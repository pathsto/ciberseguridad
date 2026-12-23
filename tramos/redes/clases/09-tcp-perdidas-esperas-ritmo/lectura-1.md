# Hasta dónde llegó

## Lo que TCP cuenta

Caso ficticio. Un cineclub barrial graba sus charlas en la `cabina` y guarda todo en la `videoteca`, un equipo que está en otra red. Por cada charla manda dos cosas: una ficha de texto, que entra en 4 segmentos, y la grabación, que ocupa 2000.

Dos frases sobre TCP, para tener a mano. Antes de mandar datos, los dos equipos abren una conexión con tres mensajes: SYN, SYN-ACK y ACK. Después, cada byte lleva un **número de secuencia**, y con esos números quien recibe ordena lo que llega y nota lo que falta.

Los bytes viajan en grupos llamados **segmentos** (*segments*): en un enlace común, hasta 1460 bytes de datos cada uno. TCP numera bytes. En esta clase numeramos segmentos, para que las cuentas entren en un papel.

IP puede perder un paquete y no avisar. Entonces, ¿cómo se entera la `cabina` de que algo no llegó? Con dos pistas: qué le confirma la `videoteca` y cuánto tiempo pasa sin que confirme.

## Una confirmación habla de todo lo anterior

En esta clase, la `videoteca` contesta cada segmento con una **confirmación** (*acknowledgment*, ACK). En una red puede juntar dos segmentos en una sola, pero si llega algo fuera de orden contesta en el acto.

La confirmación no dice «recibí este». Dice **cuál es el próximo que le falta**: `ack 4` quiere decir «tengo todo hasta el 3; me falta el 4». Por eso se la llama **confirmación acumulativa** (*cumulative acknowledgment*).

De ahí salen dos consecuencias:

- **Perder una confirmación casi nunca importa.** Si `ack 3` se pierde y llega `ack 4`, la segunda ya dice lo que decía la primera.
- **Un hueco frena la cuenta.** Si falta el 3 y llegan el 4, el 5 y el 6, la `videoteca` los guarda, pero sigue contestando `ack 3`. No puede decir «tengo hasta el 6», porque no es cierto.

## Un caso resuelto: se pierde el 3

La `cabina` manda 6 segmentos y el tercero se pierde. La ida y vuelta (*round-trip time*, RTT) tarda 40 ms. Este listado lo calculó `ritmo.py`, el programa de la práctica, con `seguir 6 rtt=40 pierde=3`. No es una captura. Está recortado: solo muestra tiempos, envíos, confirmaciones y notas.

```text
      0.0  > SYN
     40.0  < SYN-ACK
     40.0  > seg 1
     40.0  > seg 2
     40.0  > seg 3       se pierde en el camino
     40.0  > seg 4
     40.0  > seg 5
     40.0  > seg 6
     80.0  < ack 2
     80.0  < ack 3
     80.0  < ack 3       repetida
     80.0  < ack 3       repetida
     80.0  < ack 3       repetida
     80.0  > seg 3       tres confirmaciones repetidas
    120.0  < ack 7
```

Paso a paso, desde la `cabina`:

1. A los 80 ms llega `ack 2`: el 1 está. Llega `ack 3`: el 2 también.
2. Llegan tres `ack 3` más. Cada uno salió porque la `videoteca` recibió **otra cosa**: el 4, el 5 y el 6. Son **confirmaciones repetidas** (*duplicate ACKs*).
3. A la tercera repetida, la `cabina` manda otra vez el 3, sin esperar más. Se llama **retransmisión rápida** (*fast retransmit*).
4. El 3 tapa el hueco y la respuesta salta a `ack 7`: están los seis. El 4, el 5 y el 6 no se repiten.

La pérdida costó una ida y vuelta: 120 ms en lugar de 80.

**¿Por qué tres y no una?** Porque una confirmación repetida no prueba una pérdida. Si el 4 le ganó de mano al 3 por otro camino, la `videoteca` también contesta `ack 3`, y el 3 está por llegar. Tres es una apuesta razonable. No es una prueba. Es la regla clásica, la del RFC 5681, y la que usa el simulador. Linux puede repetir antes, con una o dos: lo vas a ver en la lectura 2.

## Cuando no hay quien avise

Cambiá un solo dato: se pierde el **6**, el último. Llegan `ack 2`, `ack 3`, `ack 4`, `ack 5` y `ack 6`. Son todas distintas. Después del 6 no salió nada, así que no hay ninguna repetida.

La `cabina` ve silencio. Le queda una sola herramienta: un reloj. Si pasa cierto tiempo y el 6 sigue sin confirmar, lo manda otra vez. Ese límite es el **timeout**, y cuando se cumple se dice que venció.

Con la regla clásica, la retransmisión rápida necesita que lleguen **tres segmentos después del perdido**. Por eso las pérdidas del final, y las de los envíos cortos, suelen terminar en un timeout.

## Qué no sabe quien manda

Cuando vence el timeout, la `cabina` sabe que no le llegó la confirmación. No sabe la causa: pudo perderse el segmento, perderse la confirmación o tardar cualquiera de los dos. Repite igual, y no hace daño: si el segmento ya había llegado, la `videoteca` reconoce el número y descarta la copia.

Esa protección vale **dentro de una conexión**. Si el programa abre otra y vuelve a mandar el pedido, para TCP son bytes nuevos.

> **Fuente:** la confirmación acumulativa y la idea de esperar según la ida y vuelta, de [§5.2 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html); por qué tres confirmaciones repetidas y por qué no alcanzan con pocos segmentos, de [§6.3.3](https://book.systemsapproach.org/congestion/tcpcc.html) del mismo libro, de Larry Peterson y Bruce Davie, y de §3.2 de [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html). Cuándo contesta quien recibe, de su §4.2. En inglés y solo como enlace. El caso, el programa y el listado son propios.
