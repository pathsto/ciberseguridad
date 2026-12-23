# El informe para la radio

Caso ficticio. Alguien midió con `ritmo.py` los dos enlaces que le ofrecen a la radio y dejó este informe. Salvo que diga otra cosa, la ida y vuelta es de 20 ms, la ventana del receptor es de 44 segmentos y el piso de la espera es el del RFC. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una corrida de `ritmo.py`, qué esperás que dé y, si la corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Cómo se portan los dos enlaces**
>
> 1. Si al `estudio` le llega `ack 9` y nunca vio `ack 7` ni `ack 8`, no tiene que repetir ni el 7 ni el 8.
> 2. En un envío de 8 segmentos, perder el 3 cuesta una ida y vuelta más.
> 3. En ese mismo envío, perder el 6 cuesta lo mismo que perder el 3: los dos van en el medio y hay segmentos detrás.
> 4. Con una primera medición de 400 ms, el RTO es de 1200 ms, tanto con el piso del RFC como con el de Linux.
> 5. En Linux, si la ida y vuelta es siempre de 150 ms, el RTO termina en 200 ms: es el mínimo del kernel.
> 6. Con el enlace de 220 ms y sin pérdidas, la ficha de 4 segmentos tarda 440 ms, y agrandar la ventana del receptor no la mejora.
> 7. Con el enlace que pierde el 2 %, la grabación tarda cerca de un 2 % más: hay que repetir 2 de cada 100.
> 8. Que el `estudio` haya mandado dos veces un segmento no prueba que el primero no haya llegado.
> 9. Si un segmento se pierde y su repetición también, la segunda espera dura el doble que la primera.

La radio va a elegir el enlace con este informe: lo que no corrijas, lo va a creer.
