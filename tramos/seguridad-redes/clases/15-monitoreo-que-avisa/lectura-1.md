# Cero avisos puede querer decir dos cosas (8 min)

**Caso ficticio.** Un insectario tiene un sensor en su router. Avisa cuando alguien de la red de visitas pide la página que maneja la temperatura de los terrarios. El martes se cortó la luz y todo volvió a encenderse, menos el sensor. El viernes, alguien mira la lista de avisos: vacía. «Semana tranquila», anota.

La lista estaría igual de vacía si nadie hubiera pedido la página y si la hubieran pedido cien veces. **Un sensor que funciona y no ve nada se ve igual que uno apagado.**

## Un evento que tiene que aparecer siempre

La salida es generar, cada tanto y a propósito, algo inofensivo que **tiene que** dar aviso. Lo llamamos **evento de prueba**. En el insectario, una computadora de visitas pide cada hora `/prueba-del-sensor`, y hay una regla que la reconoce.

Ahora el silencio se puede leer:

| Aviso de la prueba | Otros avisos | Qué se puede decir |
| --- | --- | --- |
| Llegó | Ninguno | El camino de esa prueba funcionó a esa hora, y las otras reglas no avisaron |
| No llegó | Ninguno | Algo se cortó. No se sabe qué pasó en la red |

La segunda fila es la importante: que **falte** la prueba es, en sí, un aviso. Alguien o algo tiene que estar esperándola.

La guía SP 800-94 del NIST lo pide para cualquier sistema de detección: comprobar cada tanto que procesa eventos y que avisa cuando corresponde. También advierte que probar sobre la red de trabajo puede interrumpir algo sin querer. Por eso el evento de prueba es un pedido a una página que no hace nada.

## Los cinco pasos hasta el aviso

Entre el pedido y la persona que lee el aviso hay cinco pasos. En esta clase, cada uno usa una herramienta que ya viste en el tramo:

| Paso | Qué hace | Si falla ahí |
| --- | --- | --- |
| **Filtro** | El router deja pasar el pedido o lo corta | No llega algo que hacía falta, o llega algo prohibido |
| **Sensor** | `tcpdump` guarda una copia de lo que pasa por una interfaz | El pedido llegó al servidor y no está en la captura |
| **Regla** | Suricata lee la captura y la compara con sus reglas | Está en la captura y ninguna regla coincide |
| **Registro** | Suricata escribe la alerta en `eve.json` | La regla coincide, pero el archivo que se consulta no la tiene |
| **Aviso** | Un script pasa la alerta a la lista que alguien lee | Está en `eve.json` y no en la lista |

Desde la lista de avisos, las cinco fallas se ven igual: no hay nada. Se distinguen mirando **en el medio**.

## Un caso resuelto

El sábado, en el insectario, encienden el sensor. A las 10:00 sale la prueba y no llega el aviso. Se sigue ese pedido, paso por paso:

1. **Filtro.** La computadora de visitas recibió un 200, y el registro del servidor tiene el pedido a las 10:00:01. Pasó.
2. **Sensor.** En la captura hay tráfico de las 10:00, pero ese pedido no está. **Se cortó acá.**

No hace falta mirar la regla: no tuvo nada que comparar. Al revisar cómo quedó encendido, `tcpdump` está mirando la interfaz de la oficina y no la de visitas.

Fijate en el orden. El corte está en el **primer** paso que recibió el pedido y no lo entregó. Si alguien hubiera empezado por la regla, la habría cambiado sin que tuviera nada malo.

> **Fuente:** comprobar cada tanto que el sistema procesa eventos y avisa, y que una prueba en producción puede interrumpir algo, salen de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.3.2.2 y su nota 13, de Karen Scarfone y Peter Mell, NIST, dominio público en Estados Unidos. Es de 2007. Cambios: paráfrasis en español; los cinco pasos, las tablas y el caso son propios.
