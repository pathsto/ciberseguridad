# Qué se pierde y qué no dice un flujo (8 min)

Un flujo es una suma, y de una suma no se vuelve a los sumandos. Mirá estas dos mañanas de un mismo equipo:

| | Paquetes que mandó, en bytes de IP | Renglón que queda |
| --- | --- | --- |
| Lunes | 60, 500, 500, 500 | 4 paquetes, 1.560 bytes |
| Martes | 390, 390, 390, 390 | 4 paquetes, 1.560 bytes |

Si empezaron y terminaron a la misma hora, los renglones son iguales y las mañanas no. El resumen perdió el tamaño de cada paquete, el orden, los flags de TCP que nuestro formato no guarda y todo el contenido.

Por eso hay frases que un flujo no puede sostener, aunque suenen bien:

- «Subió un archivo de 6 MB.» Pasaron 6 MB en paquetes IP. Ahí hay también cabeceras, y puede haber datos mandados dos veces.
- «El envío terminó bien.» No hay un campo que lo diga.
- «Lo hizo Teresa.» Hay una dirección. Quién usaba ese equipo es otro dato.

Que un flujo no tenga contenido tampoco lo hace inofensivo: decir con quién habló cada equipo, y a qué hora, ya cuenta bastante sobre una persona. Se guarda lo que alguna pregunta necesita, y por un tiempo decidido.

## Cuando nadie contesta

En un intento de conexión sin respuesta hay un renglón de ida, con uno o pocos paquetes de 60 bytes, y **ninguno de vuelta**. Eso dice que por el lugar del sensor no pasó una respuesta. No dice por qué: el servidor puede estar apagado, un filtro puede descartar el paquete sin avisar o la respuesta puede volver por otro camino.

Nuestro resumen, además, guarda solo TCP y UDP: si un router avisó por ICMP que no encontraba el equipo, o un filtro avisó por ICMP que rechazaba el pedido, ese aviso no está acá.

Es distinto de un **rechazo**. Si el equipo está prendido, pero ningún programa atiende ese puerto, lo habitual es que conteste con un `RST`, y ese paquete deja su propio renglón de vuelta.

Un renglón solo dice poco. Muchos juntos tienen una **forma**, y la forma se ve contando valores distintos en cada campo:

| Pregunta | Campo |
| --- | --- |
| ¿Cuántos equipos lo intentan? | `origen` |
| ¿Hacia cuántos equipos? | `destino` |
| ¿Hacia cuántos servicios? | `puerto_destino` |

`puerto_origen` queda afuera: el sistema elige uno casi siempre nuevo para cada conexión, así que cambia en cualquier serie.

**Caso ficticio.** En una imprenta, un registro muestra esto a la madrugada, sin ninguna vuelta:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-05T05:00:01.200Z,2026-11-05T05:00:01.200Z,10.5.1.30,41200,10.5.2.11,9100,tcp,1,60
2026-11-05T05:00:02.210Z,2026-11-05T05:00:02.210Z,10.5.1.30,51877,10.5.2.12,9100,tcp,1,60
2026-11-05T05:00:03.190Z,2026-11-05T05:00:03.190Z,10.5.1.30,38014,10.5.2.13,9100,tcp,1,60
2026-11-05T05:00:04.220Z,2026-11-05T05:00:04.220Z,10.5.1.30,60341,10.5.2.14,9100,tcp,1,60
```

Un origen, cuatro destinos y un solo puerto de destino. La forma es «un equipo busca el mismo servicio en varios».

## La forma no es la intención

Recorrer equipos o puertos para ver cuáles contestan se llama **escaneo** (*scanning*), y la guía SP 800-94 del NIST lo nombra entre lo que se puede detectar por flujos fuera de lo común. La misma guía avisa que un cambio sin mala intención también puede disparar una alarma.

En la imprenta, la forma admite al menos tres historias:

- un programa que busca impresoras a las 5:00 UTC, como todos los días;
- alguien del taller que hace un inventario;
- un programa ajeno que explora la red.

Los renglones son compatibles con las tres. Para separarlas hace falta **otro dato**: de quién es `10.5.1.30`, qué programa abrió esas conexiones, si estaba previsto y si pasó otras noches. Hasta tenerlo, la frase que se sostiene es: «`10.5.1.30` intentó llegar al puerto 9100 de cuatro equipos y el sensor no vio respuestas».

> **Fuente:** los campos habituales de un flujo, la detección de escaneos y la advertencia sobre los cambios sin mala intención salen de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §§6.1.1, 6.2.3.1 y 6.2.3.2, de Karen Scarfone y Peter Mell, NIST, dominio público en Estados Unidos. Cambios: síntesis en español y casos propios.

## Para llevarte

- Un flujo junta los paquetes de **un sentido** que comparten direcciones, puertos y protocolo. La vuelta es otro.
- El silencio que elegís cambia cuántos flujos hay, no cuántos paquetes ni cuántos bytes. Anotalo siempre.
- Dos herramientas pueden dar otra cantidad de renglones con los mismos paquetes, y tener razón las dos.
- La forma de una serie se cuenta. La causa y la intención se averiguan con otro dato.
