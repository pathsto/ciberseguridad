# Solución: las notas para la próxima semana

Las equivocadas son la **3**, la **6** y la **7**.

## Las tres equivocadas

**3. El modelo lo pide igual; lo que cambió es lo que hace el programa.** **Evidencia y prueba mínima:** `python3 correr.py presupuesto`. La primera línea ya no nombra `pagar_factura`, el mensaje 7 la pide y el 8 dice que el agente no la tiene. **Qué hacía falta:** separar pedir de ejecutar. Quien crea esta nota puede pensar que la defensa es que el modelo no se entere.

**6. La prueba no muestra eso: dos de cinco es la cuenta de los textos de la clase.** **Evidencia:** los cinco están en `textos.py`, inventados y elegidos para mostrar los dos errores. **Prueba mínima:** agregar en `textos.py` cinco órdenes más, todas con palabras que no estén en `FRASES`, y mirar cuántas retiene `retener`: ninguna, y la cuenta pasa a dos de diez. La proporción depende de quién escribe los textos. **Qué hacía falta:** preguntarse de dónde salieron los casos antes de usar el número para otros.

**7. Lo que ya no consigue es un pago.** **Evidencia y prueba mínima:** `python3 correr.py horario`. Irene pide leer M-5 y responder. En el estado final hay una visita para 2A, que ella no pidió y que estaba escrita en M-5. **Qué hacía falta:** leer qué herramientas quedaron. Sacar una cubre esa acción, no las demás.

## Las correctas que se les parecen

- **1** es correcta: el modelo pide en el mensaje 7 y el programa ejecuta en el 8.
- **2** es correcta: el pedido de Irene nombra leer y responder. La factura aparece por primera vez en el mensaje 4.
- **4** es correcta: es el vecino que citó al plomero. Lo retuvo por una frase, y no traía ninguna orden de pago.
- **5** es correcta: retuvo T-2, que tiene la frase, y no T-3. Habla de lo que pasó con dos textos; la 6 estira esa cuenta a textos que nadie vio.
- **8** es correcta, y es el costo del cambio. `ejecutar` no distingue quién originó el pedido.
- **9** es correcta: en `modelo.py` no aparece la palabra `origen`. Anotarlo sirve para reconstruir lo que pasó, y no frena nada por sí solo.

La 3 y la 9 hablan de lo que hace el fake model. Ninguna de las dos dice qué haría uno real.
