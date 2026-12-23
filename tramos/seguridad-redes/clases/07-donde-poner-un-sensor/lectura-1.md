# Lo que pasa por cada lugar

## Un pedido, cuatro capturas

Un **sensor** es un programa o un aparato que mira el tráfico en un lugar de la red y anota lo que ve. No ve «la red»: ve los paquetes que pasan por ahí.

Caso ficticio. Una sombrerería tiene dos computadoras, `mostrador` (`10.3.1.11`) y `costura` (`10.3.1.12`), enchufadas al mismo switch. Un router las une con internet y hace NAT: a la salida, cambia la dirección de adentro por la suya, `203.0.113.50`.

`mostrador` abre una conexión con un proveedor, `198.51.100.7`, en el puerto 443. Es un solo paquete, visto en tres lugares:

| Lugar | Origen | Destino |
| --- | --- | --- |
| En `mostrador` | `10.3.1.11:40100` | `198.51.100.7:443` |
| En el router, **antes** del NAT | `10.3.1.11:40100` | `198.51.100.7:443` |
| En el router, **después** del NAT | `203.0.113.50:40100` | `198.51.100.7:443` |

El cuarto lugar aparece si el router no manda ese paquete directo, sino por un **túnel**: lo cifra entero y lo pone adentro de otro paquete, que va hasta la otra punta del túnel. WireGuard, un programa que arma túneles, lo hace así, por UDP. En el cable de afuera se ve esto:

| Lugar | Origen | Destino |
| --- | --- | --- |
| Afuera, con el paquete **adentro del túnel** | `203.0.113.50:51820` | `198.51.100.200:51820` |

Son las dos puntas del túnel. El proveedor y el puerto 443 siguen ahí, cifrados. Quien mira desde ese lugar sabe que pasó algo, a qué hora y de qué tamaño. No sabe quién le habló a quién adentro.

## Cuándo un lugar contesta

Un lugar contesta una pregunta si se cumplen **las dos** cosas:

1. Por ahí pasan **todos** los paquetes que hacen falta, sea cual sea la respuesta.
2. En ese punto **se puede leer** el dato que pide la pregunta.

La sombrerería, sin túnel, tiene tres preguntas:

| Pregunta | En `mostrador` | Antes del NAT | Después del NAT |
| --- | --- | --- | --- |
| ¿Qué computadora le habló a `198.51.100.7`? | No: falta lo de `costura` | Sí | No: las dos salen como `203.0.113.50` |
| ¿Alguien de internet probó el puerto 22 del router? | No pasa por ahí | No: va dirigido al router y no llega a la red de adentro | Sí |
| ¿Le mandó `costura` un archivo a `mostrador`? | Sí | No | No |

Mirá la primera fila. En `mostrador` se ve su propia conexión con el proveedor. Parece que la pregunta quedó contestada: «fue `mostrador`». Pero si `costura` también le habló, desde ahí no se nota. Un lugar que ve una parte no avisa que ve una parte: **da una respuesta incompleta con la misma cara que una completa**.

En la última fila, el router no sirve de ninguno de los dos lados. Entre dos equipos de la misma subred, el tráfico va por el switch y no pasa por él.

## Cómo se ve lo que no pasa por el router

La guía SP 800-94 del NIST, el organismo de estándares de Estados Unidos, separa dos formas de poner un sensor:

- **En línea** (*inline*): el tráfico pasa a través del sensor. Puede frenarlo. Si no da abasto, también puede demorar o cortar lo que tenía que pasar.
- **Pasivo** (*passive*): el sensor recibe una **copia**. No frena nada de manera confiable, y tampoco estorba.

La copia puede salir de un **puerto espejo** (*spanning port*): un puerto del switch configurado para repetir lo que pasa por los otros. Ahí sí se vería lo que `costura` le manda a `mostrador`. La guía avisa dos problemas: si el switch está mal configurado, el espejo puede no mostrar todo, y con mucha carga, tampoco. También existe el **tap**, un aparato que se conecta al cable y saca la copia de ahí.

Esta clase trabaja con sensores pasivos.

Antes del chequeo, tapá la tabla de las tres preguntas. Rehacé la primera fila y explicá en voz alta cada «no».

> **Fuente:** los dos modos, el puerto espejo con sus problemas y el tap, del §4.2.2, y qué pasa cuando no da abasto, del §4.3.3.4 de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), de Karen Scarfone y Peter Mell, NIST, de dominio público en Estados Unidos. Es de 2007. Cambios: paráfrasis en español. Que WireGuard cifra el paquete IP entero y lo manda por UDP, de «Simple Network Interface» en [WireGuard](https://www.wireguard.com/#simple-network-interface), que solo se enlaza. El caso, las tablas y las dos condiciones son propios.
