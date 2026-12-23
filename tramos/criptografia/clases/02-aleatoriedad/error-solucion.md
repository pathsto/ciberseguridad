# Solución: la nota de Ismael

Las equivocadas son la **4**, la **6** y la **8**.

## Las tres equivocadas

**4. Que no se adivine no quiere decir que no se copie.** **Evidencia:** el enlace queda escrito en el correo, en el historial y en cualquier captura. Quien lo encuentra no adivina nada: lo usa. **Prueba mínima:** un caso. Alguien abre dentro de un año un buzón viejo donde quedó el enlace sin usar. Con vencimiento, la página lo rechaza; sin vencimiento, lo deja entrar, con 128 bits o con 1.000. **Qué hacía falta para darse cuenta:** preguntar contra qué protege cada medida. El tamaño frena a quien prueba; el vencimiento y el uso único, a quien ya lo tiene.

**6. El tope es por cuenta y la cuenta que se hizo también.** **Evidencia:** 10.000 cuentas por 100 intentos son un millón de intentos sobre códigos de un millón de valores. En promedio acierta una vez. La chance de entrar por lo menos en una es de alrededor del 63 %, no de 1 en 10.000. **Prueba mínima:** 10.000 × 100 ÷ 1.000.000 = 1. **Qué hacía falta:** separar «esta cuenta» de «alguna cuenta». Supone que cada cuenta tiene un código activo, y quien ataca lo puede lograr pidiendo la recuperación de todas.

**8. La búsqueda descarta lo que probó.** **Evidencia:** la parte 4 de la práctica. El token hecho con la hora en milisegundos no apareció buscando por segundos, y depende de la hora. **Prueba mínima:** `python3 generar.py milisegundos` y la búsqueda por segundos: se espera `No apareció`; por milisegundos en la misma media hora, `Apareció`. **Qué hacía falta:** leer qué semillas se probaron.

## Las correctas que se les parecen

- **1** es correcta: los dos piden 16 bytes al azar, 128 bits. Cambia cómo se escriben.
- **2** es correcta: lo que se conoce no suma valores.
- **3** se parece a la 8, y no tiene su defecto: concluye solo sobre las semillas que se probaron. Es una implicación leída al derecho: si hubiera salido de una de esas, habría aparecido.
- **5** es correcta: hay un resultado por hora. El hash cambia cómo se ve y no cuántos hay.
- **7** se parece a la 6 y habla de una sola cuenta: 100 sobre 1.000.000 es 1 en 10.000.
- **9** es correcta: con un bit más, cada valor anterior se parte en dos.

Buscar «una equivocada por par» no alcanza: la 1 y la 2 son las dos correctas, y la 4 no tiene pareja.
