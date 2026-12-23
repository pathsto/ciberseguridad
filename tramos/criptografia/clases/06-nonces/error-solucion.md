# Solución: la guía para los puestos nuevos

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Una copia vieja trae un contador viejo.** Guardar antes de mandar cuida el momento del corte. La copia no se corta: está entera, y dice un número que ya se usó. **Evidencia y prueba mínima:** en papel, escribir el archivo del día de la copia, por ejemplo 30, y los números usados desde entonces, del 30 al 41. Al restaurar, el próximo aviso lee 30, guarda 31 y sale con 30, aunque respete el orden. **Qué hacía falta:** separar «el archivo se escribió bien» de «el archivo es el último». Con una clave nueva, sí se puede seguir.

**6. No saber qué usó el otro no hace que se repitan.** Con nonces al azar, los avisos de los dos puestos se suman y listo. **Evidencia y prueba mínima:** la cuenta. Dos puestos con cien avisos por día son 73.000 por año. En diez años, 730.000 avisos hacen unas 266.000 millones de parejas, y 2^96 es un 7 seguido de 28 cifras. La probabilidad es de unas 3 en 10^18. **Qué hacía falta:** contar parejas y dividir, en lugar de guiarse por la falta de coordinación. Coordinar es necesario con contadores. Al azar, lo que se vigila es el límite de 2^32 usos entre todos.

**8. Lo que se pierde es la clave, no el número.** **Evidencia y prueba mínima:** la frase del §5.1.1 del RFC 5116. Dice que repetir afecta la confidencialidad de esos dos mensajes, y además «*all of the authenticity and integrity protection provided by that key*»: toda la autenticidad y la integridad que da esa clave. Los avisos que siguen se podrían falsificar. **Qué hacía falta:** separar los dos daños. El secreto se pierde en dos avisos; la confianza en el tag, en todos los de la clave.

## Las correctas que se les parecen

- **1** es correcta: el nonce no alcanza para armar la secuencia. Falta la clave.
- **3** es correcta y se parece a la 8: en las dos aparece dos veces el mismo nonce. En la 3 no se cifra nada nuevo; son los mismos bytes.
- **4** es correcta: al azar no hay memoria que perder.
- **5** es correcta y se parece a la 6. Con contadores hace falta la parte distinta, y la 5 la tiene.
- **7** es correcta y se parece a la 2. Guardar antes sirve para el corte, que es lo que dice la 7, y no para la copia.
- **9** es correcta: es lo que mostró `avisos.py gcm`. Para abrir no hay nada raro en ninguno de los dos.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y no hay una por cada par.
