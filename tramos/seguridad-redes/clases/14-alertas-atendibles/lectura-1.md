# Qué merece interrumpir a alguien (8 min)

Una alerta o aviso (*alert*) es un mensaje de un programa para una persona. No arregla nada por sí solo: sirve si quien lo recibe puede decidir algo. Y cada uno cuesta: corta un trabajo, una comida o el sueño. Cuando llegan demasiados, se empiezan a leer por arriba, y el importante pasa entre los demás.

El libro de Google sobre operar servicios propone que un aviso que interrumpe cumpla cuatro condiciones: que pida urgencia, que haya algo para hacer, que esa respuesta necesite pensar y que el problema sea nuevo. Si la respuesta es siempre la misma, conviene automatizarla. Si puede esperar hasta la mañana, va a una lista de pendientes.

El libro habla de servicios que se caen, y ahí el daño se nota. En seguridad, a veces nadie se queja mientras se copian datos o se cambian archivos. Por eso esta clase toma las preguntas del libro y les suma otra: qué hay en juego.

## La gravedad es un punto de partida

Casi toda herramienta le pone un número a cada aviso. En Suricata, un programa que compara el tráfico con reglas, el número suele venir de la clase que le puso quien escribió la regla, y **el 1 es el más alto**. Esa persona no sabe qué guarda tu servidor, qué estaba previsto hoy ni si el pedido funcionó. Si el aviso dice `allowed`, Suricata no frenó el pedido; no dice qué contestó el servidor.

El número dice «este tipo de cosa puede ser seria». No dice «esto, acá y ahora, es lo primero». Para eso se miran tres cosas:

1. **Qué hay en juego.** Qué equipo es, qué guarda y si lo que se pierde se puede recuperar.
2. **Qué evidencia hay.** Qué muestran otros registros, además del aviso.
3. **Qué cambia si espera.** ¿Sigue pasando? ¿Hay una hora a partir de la cual es peor?

Con eso, cada aviso termina en uno de tres lugares:

| Decisión | Cuándo |
| --- | --- |
| **Ahora** | Los registros muestran algo que sigue, nada previsto lo explica y esperar puede empeorarlo |
| **Espera** | Hay una pregunta sin contestar, pero no hay señales de que esperar unas horas empeore algo |
| **Cierra** | Ya terminó, un registro lo explica entero y no queda nada por hacer. Se anota cuál |

Son reglas de esta clase, no de una norma. Otra organización puede usar otras. Lo que no cambia es que estén escritas antes de que suene el primer aviso.

## Un caso resuelto

**Caso ficticio.** En una fábrica de paraguas son las 17:20. Hay dos avisos y tiempo para uno:

| | Hora | Gravedad | Aviso |
| --- | --- | --- | --- |
| 1 | 17:02 | 1 | Un equipo prueba puertos de `moldes` |
| 2 | 17:11 | 3 | Contraseñas equivocadas en `pedidos` |

La gravedad manda al primero. Antes de seguirla, se buscan los dos en los otros archivos:

- **Aviso 1.** El calendario dice: «martes de 17:00 a 17:30, inventario de puertos desde `10.4.1.9`». Hoy es martes, el origen es ese equipo y los puertos son los de la lista. Era una prueba prevista y no deja nada pendiente. **Se cierra** y se anota el renglón del calendario.
- **Aviso 2.** El registro de `pedidos` muestra 60 intentos fallidos con la cuenta `ventas` y, a las 17:14, **uno que entró**. Desde entonces, esa sesión baja una factura por segundo. Nada en el calendario lo explica. **Va ahora**.

La gravedad no estaba mal: probar puertos puede ser serio y equivocarse de contraseña es de todos los días. Lo que decidió fue lo que cada aviso no traía.

Fijate también en lo que **no** se dijo. No está probado que «entraron a robar». Se sabe que hubo 60 fallos, una entrada y muchas descargas. Quién las hace se averigua después, y no hace falta saberlo para actuar.

> **Solo consulta:** [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/), de Rob Ewaschuk, en inglés: las condiciones para interrumpir a una persona. [Meta Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/meta.html), de Suricata, en inglés: la clase de una regla y su prioridad. Paráfrasis.
>
> **Fuente:** que los incidentes no se atiendan por orden de llegada y que la prioridad considere el equipo, el impacto, el tiempo y si se puede recuperar sale de [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3), RS.MA y RS.MA-03, del NIST, dominio público en Estados Unidos. Cambios: síntesis en español; las tres decisiones y el caso son propios.
