# Solución: las notas del club de aeromodelismo

Las equivocadas son la **2**, la **6** y la **9**.

## Las tres equivocadas

**2. El orden no salva los datos.** **La refuta F2:** es un reemplazo, y nada copia de una base a la otra. La nueva existe antes, y vacía. Al borrar la vieja se va lo que había. **Prueba mínima:** en una nube de prueba, una base con una sola fila inventada: aplicar el mismo cambio y buscar la fila. Con los programas de la clase, `borrado` contesta `frena` con las dos acciones en cualquier orden. **Qué hacía falta:** separar «hay una base» de «están los datos».

**6. Ese valor no decide.** **La refuta F2:** lo que no se sabe es una etiqueta. La regla de almacenamiento mira `publico`, que se sabe y es `false`. Contesta `pasa`. **Prueba mínima:** un caso en `mis_pruebas.json` con `publico: false` y `"etiquetas": true` en `after_unknown`. **Qué hacía falta:** preguntar si lo que falta puede cambiar la respuesta.

**9. Ese modo no toca los archivos.** **La refuta F3:** los archivos dicen 14. `-refresh-only` pone el estado en 1, y el próximo plan común compara lo que hay con los archivos y propone 14 otra vez. Si 1 fuera lo decidido, se cambian los archivos. Además, nadie mostró esa decisión. **Prueba mínima:** en una nube de prueba, usar `-refresh-only` y después pedir un plan común. **Qué hacía falta:** recordar que son tres lugares, y que los archivos mandan.

## Las que se sostienen

- **1:** entre 8000 y 9000 no están ni el 22 ni el 3389 (F2). La regla de puertos no dice que abrirlos sea buena idea: dice que D2 se cumple.
- **3** se parece a la 6: en las dos falta un valor. Acá falta el origen de un 3389, que es justo lo que decide.
- **4:** antes leía lo de 2026 y ahora todo el depósito. El `*` sigue adentro de un depósito nombrado, así que D3 se cumple. Si alguien lo pidió es otra pregunta.
- **5:** así se juntan las respuestas. Los cambios buenos van en otro plan.
- **7** se parece a la 9, porque las dos hablan de las copias. Esta acierta: los archivos dicen 14, y un plan lleva lo que hay hacia ellos.
- **8:** la marca avisa que no hay que mostrarla, y no la saca del estado. Quien abre el archivo la lee (F4).
