# Solución: la guía para instalar otro agente

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. La misma orden no lleva siempre la misma firma.** Usado como viene, ML-DSA mezcla un dato nuevo al azar en cada firma. **Evidencia y prueba mínima:** `python primera_firma.py` firma dos veces la misma orden, dice `False` cuando pregunta si las firmas son iguales, y las dos pasan. Si el agente recordara firmas, la orden que Irene mandó dos veces se cumpliría dos veces. **Qué hacía falta:** recordar lo que identifica a la orden, que es su número.

**6. En el agente está la clave pública de Irene, no la privada.** Con ella se comprueba y no se firma. **Evidencia y prueba mínima:** `python mac_o_firma.py` muestra que la clave pública no sabe firmar y que una orden firmada con otra clave no pasa. Quien se meta en un agente puede hacer daño: mover las compuertas de ese agente sin ninguna orden, o cambiarle la lista. Lo que no obtiene es una firma nueva de Irene. **Qué hacía falta:** preguntar cuál de las dos claves está en cada lugar. Con un MAC, la frase sería cierta.

**7. Devolver una clave no la borra.** Bruno puede tener una copia, y el agente no se entera de que la devolvió. Mientras `bruno` esté en la lista, su firma pasa. **Evidencia y prueba mínima:** `python seis_casos.py` hace pasar el mensaje 1, y con `--sin-irene` el mismo mensaje deja de pasar. Cambió la lista y nada más; con Bruno es igual. **Qué hacía falta:** buscar qué mira el agente para decidir. Mira la lista.

## Las correctas que se les parecen

- **1** es correcta: se firman bytes. Lo muestra el caso 7 que agregaste en la parte 3.
- **3** es correcta: las claves públicas no son un secreto. El daño está en agregar o cambiar una.
- **4** es correcta: ningún paso de `decidir` sabe cuál es la compuerta que convenía.
- **5** es correcta y se parece a la 6: las dos hablan de alguien que consigue una clave. En la 5 es la privada, que sirve para firmar.
- **8** es correcta: el contexto con el que se firmó no es el que usa el agente. Es el caso 5.
- **9** es correcta: la biblioteca da la misma excepción en los tres casos.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y dos de ellas no tienen al lado una frase parecida.
