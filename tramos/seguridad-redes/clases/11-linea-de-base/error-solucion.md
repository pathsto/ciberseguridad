# Solución: el parte del taller de cajas de música

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Es una explicación posible que los registros contradicen.** **Evidencia:** las actualizaciones de `oficina` salen los miércoles a las 18 desde una sola dirección, `203.0.113.60`. El 1 de diciembre fue martes, los flujos son de las 14, van a doce direcciones y ninguna es esa. `actualizaciones.txt` no tiene ningún renglón de ese día. **Prueba mínima:** `python3 linea.py destinos datos/dia-15.csv oficina` y buscar `203.0.113.60`: no está. **Qué hacía falta:** tratar «puede ser una actualización» como algo para descartar, no como la respuesta.

**5. «Dentro» compara con lo que ya pasaba, no con lo que hace falta.** **Evidencia:** `198.51.100.77:443` aparece los catorce días, y `destinos.txt` lo tiene dado de baja. **Prueba mínima:** `python3 linea.py destinos datos/historia.csv mostrador` y poner cada destino al lado de la lista. Uno no está entre los necesarios. **Qué hacía falta:** hacer una segunda comparación, contra lo que el equipo necesita.

**7. Con ese día adentro, se nota peor.** **Evidencia:** el máximo de destinos de `oficina` pasaría de 5 a 16. Otro día con dieciséis quedaría dentro. **Prueba mínima:** agregar el 16 a tu lista de destinos y volver a sacar mínimo, máximo y mediana. La mediana sigue en 4, pero el rango pasa a ser de 1 a 16. **Qué hacía falta:** recordar que un solo día estira el rango, y no sumar días con un desvío abierto.

## Las que se sostienen y se les parecen

- **1** también da una explicación, como la 3. Acá `tareas.txt` y `copias.log` cubren todo lo que cambió: hora, destino y tamaño.
- **2** habla de quedar dentro, como la 5, pero no saca una conclusión de más. Los bytes están en el rango y los destinos no.
- **4** es correcta y cuidadosa: dice que coincide con lo previsto, no que el apagado esté confirmado.
- **6** habla de cambiar la línea, como la 7. Es correcta: al quitar el programa bajan los destinos y desaparece la hora 06. Hay que recalcular con días posteriores.
- **8** separa dos comparaciones: contra la historia, que no existe, y contra el alta, que sí.
- **9** se queda en lo que dice `copias.log`: hubo un rechazo, sin motivo del intento.
