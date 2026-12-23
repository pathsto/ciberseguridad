# Solución: el informe para el cineclub

Las equivocadas son la **3**, la **5** y la **7**. Las pruebas con `ritmo.py` se corrieron, en `labs/09-tcp-perdidas`. Calculan con reglas: muestran lo que las reglas dicen, no una red.

## Las tres equivocadas

**3. No alcanza con que haya segmentos detrás: tienen que ser tres.** Después del 3 salen cinco; después del 6, solo el 7 y el 8. Llegan dos confirmaciones repetidas y la regla clásica pide tres. (Linux podría repetir antes, pero el informe habla de las reglas clásicas). **Evidencia:** el dibujo de los ocho segmentos, contando qué provoca cada `ack`. **Prueba mínima:** `python3 ritmo.py medir 8 pierde=3` da 60 ms y `python3 ritmo.py medir 8 pierde=6`, 1060. **Qué hacía falta:** contar cuántos quedan detrás, en vez de mirar si está «en el medio».

**5. El piso de Linux va sobre el margen, no sobre el total.** Si las mediciones no cambian, RTTVAR se achica, pero al margen no se le permite bajar de 200 ms. El RTO queda en 150 + 200 = 350 ms. **Evidencia:** la cuenta de la lectura 2, y el código que cita. Con un RTO de 200 y una ida y vuelta de 150, un atraso de 50 ms ya provocaría una repetición de más. **Prueba mínima:** `python3 ritmo.py rto 150 150 150 150` termina en 350,00 en la columna de Linux. **Qué hacía falta:** preguntar a qué número se le aplica el mínimo.

**7. La cuenta de los repetidos está bien; la conclusión, no.** Es cierto que se manda cerca de un 2 % más. Lo que alarga la transferencia es que cada pérdida achica la ventana de congestión, y con menos segmentos en viaje hacen falta más idas y vueltas. **Evidencia:** la grabación pasa de 960 ms a unos 4800: cinco veces más, no un 2 %. **Prueba mínima:** `python3 ritmo.py medir 2000` da 960, y `python3 ritmo.py medir 2000 perdida=2 semillas=100`, 4810 en el del medio y 3480 en el menor. **Qué hacía falta:** separar cuánto se manda de más y cuánto se tarda.

## Las correctas que se les parecen

- **1** es correcta: `ack 9` dice que llegó todo hasta el 8. Las otras dos pudieron perderse, o quien recibe pudo juntar varias en una sola. No importa.
- **2** es correcta: 60 ms en lugar de 40. Se parece a la 3, y la diferencia es cuántos quedan detrás.
- **4** es correcta: 400 + 4 × 200 = 1200, que supera el segundo del RFC, y el margen, 800, supera los 200 ms de Linux. `ritmo.py rto 400` lo muestra. Se parece a la 5: acá los pisos no actúan.
- **6** es correcta: son dos idas y vueltas, y los 4 segmentos ya entran juntos. `ritmo.py medir 4 rtt=220 ventana=1000` da 440 también.
- **8** es correcta: pudo perderse la confirmación, o llegar tarde. En el simulador eso no pasa, pero la afirmación habla de una captura. Prueba que no llegó a tiempo la confirmación, nada más. Hace falta una captura del otro lado.
- **9** es correcta: el timeout se duplica. `ritmo.py seguir 8 pierde=8,9` muestra uno de 1000 ms y después otro de 2000.

Los atajos no sirven acá. Los pares 2 y 3, y 4 y 5, tienen una equivocada cada uno, pero la 7 no tiene pareja, y la 6 y la 8 son correctas aunque suenen a excusa.
