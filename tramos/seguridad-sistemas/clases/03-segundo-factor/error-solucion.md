# Solución: la guía para el segundo factor del panel

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Que el origen esté firmado no lo comprueba.** La firma dice que nadie lo cambió después. Qué origen es, lo tiene que mirar el panel. **Evidencia y prueba mínima:** `python diez_respuestas.py` muestra la respuesta B: la firma pasa y el origen es `https://pruebas.panel.anillado.example`. Si le sacás a `decidir.py` el paso del origen, `python check.py passkeys` marca tres casos. **Qué hacía falta:** separar «no cambió» de «es el que esperaba».

**5. El código sirve si llega a tiempo.** Cambia cada 30 segundos, y el panel acepta también el anterior: hay hasta un minuto para pasarlo. **Evidencia y prueba mínima:** `python sitio_falso.py` manda al panel, a los 8 segundos, el código que Nadia escribió en la página falsa, y el panel lo acepta. **Qué hacía falta:** preguntar cuánto tarda en pasarlo un programa, no una persona.

**7. Las banderas de una respuesta correcta pueden sumar más de 5.** Una passkey que tiene copia trae además 8 y 16. **Evidencia y prueba mínima:** la respuesta E de `python diez_respuestas.py` trae 29, con presencia y verificación. Con la regla de la guía, `python check.py passkeys` la marca para revisar. **Qué hacía falta:** mirar cada bandera por separado, no la suma.

## Las correctas que se les parecen

- **1** es correcta: el panel calcula los códigos con ese secreto, y cualquiera que lo tenga hace la misma cuenta.
- **2** es correcta: con una clave pública se comprueba y no se firma. La 1 y la 2 hablan de copiar una lista, y lo que cambia es qué hay en ella.
- **4** es correcta con esta comprobación: anota el paso solo cuando acepta. `python check.py codigos` lo prueba en «el código del paso actual, después de equivocarse». Eso no quita que el panel limite los intentos.
- **6** es correcta: el desafío de hoy es otro. Es la respuesta D. La firma pasa igual que ayer.
- **8** es correcta: es la respuesta I. La firma pasa y el algoritmo ya no está en la lista.
- **9** es correcta: pedir el código es lo que hace la página falsa de `sitio_falso.py`, y le alcanza.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y la 3 y la 6 hablan las dos de una firma que pasa.
