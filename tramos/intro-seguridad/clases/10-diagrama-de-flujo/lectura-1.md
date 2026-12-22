# Tres dibujos de la misma página

## La verdulería (4 min)

**Caso ficticio.** Una verdulería recibe pedidos por una página web. La dueña pregunta: «¿Por dónde pasa la dirección de una clienta?». Tres personas le contestan con un dibujo.

- El empleado dibuja las pantallas: menú, carrito, gracias por su compra.
- La técnica dibuja los equipos: un celular, una antena, un servidor.
- El repartidor dibuja los pasos: elegir, pagar, armar el cajón, entregar.

Los tres dibujos dicen algo cierto. Antes de seguir, anotá cuál usarías para contestarle a la dueña y qué le falta. Mirá también el dibujo que hiciste en la pregunta previa: ¿a cuál de los tres se parece?

## El lavadero (8 min)

Modelar amenazas empieza por una pregunta: **¿en qué estamos trabajando?** Recién después se pregunta qué puede salir mal. En esta clase contestás solo la primera. Para eso se usa mucho el **diagrama de flujo de datos** (*data flow diagram*, DFD): muestra qué datos se mueven, entre quiénes y dónde quedan guardados.

Vas a usar cuatro símbolos y un código para cada pieza:

| Pieza | Cómo se dibuja | Qué es |
|---|---|---|
| **Entidad externa** (*external entity*), E | Rectángulo | Una persona o un sistema que el equipo no controla y que envía o recibe datos |
| **Proceso** (*process*), P | Rectángulo de puntas redondeadas | Un programa propio que recibe datos y hace algo con ellos |
| **Data store**, D | Cilindro | Un lugar donde los datos quedan guardados: un archivo, una lista, una base |
| **Flujo de datos** (*data flow*), F | Flecha | Datos que van de una pieza a otra |

Otros textos dibujan el proceso como un círculo y el data store como dos líneas paralelas. Cambia la forma, no la idea.

**Ejemplo resuelto · caso ficticio.** En un lavadero, la empleada escribe en un programa el nombre, el teléfono, las prendas y el importe. El programa guarda una ficha. Cuando la ropa está lista, la empleada lo marca y el programa le manda un mensaje a la clienta. La empleada puede ver en pantalla las fichas pendientes.

![Dos rectángulos, E1 Empleada y E2 Clienta; un proceso, P1 Registro, y un data store, D1 Fichas. F1 va de la empleada al registro y F5 vuelve. F2 va del registro a las fichas y F3 vuelve. F4 va del registro a la clienta.](img/lavadero.svg)

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Nombre, teléfono, prendas, importe; aviso de «lista» |
| F2 | P1 → D1 | La ficha completa y su estado |
| F3 | D1 → P1 | Fichas pendientes; teléfono de la clienta |
| F4 | P1 → E2 | Aviso de ropa lista |
| F5 | P1 → E1 | Fichas pendientes |

1. **Busco quién está afuera.** La empleada y la clienta son personas: nadie las programa. Las dos son entidades externas, aunque una trabaje en el lavadero.
2. **Busco qué trabaja y qué guarda.** El programa actúa: es un proceso. La ficha espera: es un data store. Un data store no manda mensajes ni se escribe solo. Por eso toda flecha tiene un proceso en al menos una punta.
3. **Rotulo con datos.** «Tocar Guardar» es una acción. «Nombre, teléfono, prendas, importe» dice qué viaja.

**Reglas de dibujo para esta clase.** Así dos personas llegan al mismo diagrama:

- Una sola flecha por cada par origen → destino, con todos los datos que van en ese sentido. La vuelta es otra flecha.
- Leer un data store se dibuja con una flecha del data store al proceso. El pedido de lectura no se dibuja.
- El celular o la computadora van adentro de la entidad que los usa.
- Las redes no son una pieza. El camino (internet, mensaje de texto) se anota en la tabla.
- El número de un flujo sirve para nombrarlo. No indica el orden en que pasan las cosas.

Tapá el dibujo y rehacelo de memoria. Después seguí con el chequeo.

> **Fuentes:** adaptado de [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), secciones «Data Flow Diagrams» y «Scope your work», de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y de [Modelado de amenazas en la práctica](https://devguide.owasp.org/es/04-design/01-threat-modeling/01-threat-modeling/), de OWASP Developer Guide, CC BY-SA 4.0. Cambios: traducción, síntesis, casos y reglas de dibujo propios. Solo enlace: los símbolos siguen [DFD3](https://github.com/adamshostack/DFD3), de Adam Shostack; las formas alternativas y el papel del proceso entre dos piezas están en [Microsoft Learn](https://learn.microsoft.com/es-es/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/2-process-the-task-element).
