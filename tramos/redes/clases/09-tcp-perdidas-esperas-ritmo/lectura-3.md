# Cuánto mandar sin esperar

## Dos ventanas, dos límites

Si la `cabina` mandara un segmento y esperara su confirmación antes del siguiente, los 2000 de la grabación costarían 2000 idas y vueltas. Por eso TCP deja tener varios **en viaje**: mandados y sin confirmar. ¿Cuántos? El menor de dos números:

| | Ventana del receptor (*receive window*) | Ventana de congestión (*congestion window*, cwnd) |
| --- | --- | --- |
| Quién la fija | Quien recibe, y la anuncia en cada confirmación | Quien manda, y no la anuncia |
| Qué cuida | La memoria del que recibe | La red del medio |
| De dónde sale | Del lugar libre que le queda | De una estimación: sube si todo llega, baja si algo se pierde |
| ¿Se ve en una captura? | Sí, es un campo de la cabecera. Va en bytes y suele estar achicado por un factor que se acuerda en la apertura | No. Se deduce, o se le pregunta al sistema que manda |

Si el receptor anuncia 4 y la ventana de congestión es 30, hay 4 en viaje. Mejorar la red no cambia nada: hay que mirar por qué el receptor anuncia tan poco.

## Cómo se mueve la ventana de congestión

Al empezar, la `cabina` no sabe cuánto aguanta la red. Entonces prueba:

1. **Arranque lento** (*slow start*). Linux empieza con 10 segmentos y suma uno por cada segmento confirmado. En cada ida y vuelta, la ventana se duplica: 10, 20, 40.
2. **Una pérdida se toma como señal de red llena.** Si otros segmentos siguen llegando y la pérdida se detectó por las confirmaciones, la ventana baja a la mitad de lo que había en viaje, y desde ahí sube de a uno por ida y vuelta.
3. **Si venció el timeout**, la señal es peor: la ventana vuelve a **un segmento** y crece otra vez desde ahí.

Es la versión clásica, la del RFC 5681. Linux usa por defecto CUBIC, que baja a cerca del 70 % en vez de la mitad y sube de otra forma. La idea es la misma: **una pérdida se paga dos veces**, una al repetir y otra al seguir más despacio.

## Demora o pérdida: qué pesa más

La **demora** se cobra una vez por ida y vuelta. Para saber cuánto cuesta, contá idas y vueltas. La ficha usa dos: una para abrir y otra para los datos. La grabación usa muchas más.

La **pérdida** se cobra solo cuando toca, y ahí depende de dónde cayó:

- En un envío corto casi nunca toca. Si toca, es fácil que no haya tres segmentos detrás. Con las reglas clásicas, el precio es un timeout completo. Linux suele pagar menos, pero también espera.
- En un envío largo toca siempre. Casi todas se reparan rápido, pero cada una achica la ventana, y con una ventana chica hacen falta más idas y vueltas.

Entonces, ¿cuál pesa más? **No hay una respuesta para todos los casos.** Depende del tamaño, de las dos ventanas y de los números. Por eso, en la práctica vas a predecir y medir cuatro combinaciones, y después vas a cambiar una sola cosa.

## Qué deja afuera el simulador

`ritmo.py` aplica estas reglas en un mundo más simple que cualquier red:

- la ida y vuelta es siempre igual, y el enlace no tiene límite de velocidad;
- se pierden solo segmentos con datos, por sorteo. En una red, las pérdidas suelen venir juntas, cuando una cola se llena;
- nada llega desordenado y el receptor confirma cada segmento en el acto. En una red suele contestar cada dos, así que en una captura vas a ver menos confirmaciones;
- no tiene SACK, la detección por tiempo ni CUBIC: repite con tres repetidas o cuando vence el timeout, nunca antes.

Sirve para comparar un caso con otro y entender por qué. No sirve para decir cuánto va a tardar tu descarga. Sobre todo, falta la velocidad del enlace: un archivo grande por un enlace lento tarda aunque no haya demora ni pérdida.

## Decidí vos

Una inmobiliaria ficticia manda por el mismo enlace consultas de tres segmentos y, a la noche, una copia de miles. La ida y vuelta es larga y no se pierde nada. Le ofrecen tres cosas: un enlace con menos pérdidas, uno más corto y un receptor con más memoria. Antes del chequeo, pensá qué cambia cada una para la consulta y para la copia.

## Para llevarte

- `ack 4` dice que llegó todo hasta el 3. En las reglas clásicas, tres repetidas hacen repetir enseguida; sin ellas, hay que esperar el timeout. Linux puede repetir antes, con una o dos.
- El RTO es el promedio más un margen, con un piso. El RFC pide un segundo en total; Linux, 200 ms de margen. Con cada falla se duplica.
- En viaje hay, como mucho, el menor de los dos límites: lo que anuncia el receptor y lo que se permite quien manda.
- La demora se paga por ida y vuelta. La pérdida, según dónde cae y cuánto achica la ventana.

> **Fuente:** las dos ventanas, el arranque lento y las dos formas de bajar, de §§3.1 y 3.2 de [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html) y de [§6.3 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/congestion/tcpcc.html), que también explica CUBIC. Que una red suele confirmar cada dos segmentos, de §4.2 del mismo RFC. La ventana que anuncia el receptor y su factor, de [§5.2 del libro](https://book.systemsapproach.org/e2e/tcp.html), y por qué el tamaño del envío cambia qué pesa más, de [§1.5](https://book.systemsapproach.org/foundation/performance.html). Los 10 segmentos, de `TCP_INIT_CWND` en [tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h); la baja de CUBIC, 717/1024, de [tcp_cubic.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_cubic.c), versión 6.12. Todo en inglés y solo como enlace. Los casos y el simulador son propios.
