# Solución: la propuesta para el mes que viene

Las equivocadas son la **4**, la **6** y la **8**.

## Las tres equivocadas

**4. Con la ficha de E-21 no se llega a la tarea.** **Evidencia y prueba mínima:** `python3 buscar.py E-21` dice que la balanza anda y que manda los datos por la caja de red del depósito. No dice que esa caja se retiró ni que falta conectar una toma en E-40. Para eso hay que buscar E-33 y después E-40. **Qué hacía falta:** comparar lo que trae la primera ficha con lo que pide el resultado esperado. Agregar una ficha es una buena idea cuando una sola búsqueda, sabida de antemano, trae todo.

**6. Ninguna herramienta puede averiguar algo que nadie decidió.** **Evidencia:** la última norma del caso dice que no hay ninguna sobre llevarse equipos y que nadie lo decidió todavía. **Prueba mínima:** `python3 buscar.py E-15` dice «Sin novedades», y las otras dos herramientas no buscan nada: una crea tareas y la otra manda avisos. **Qué hacía falta:** separar un dato que está en algún lado de uno que no existe.

**8. Esa cuenta no mide a ningún modelo.** **Evidencia y prueba mínima:** `modelo.py` busca la respuesta en `respuestas.json`, que empieza diciendo que son inventadas para la clase; `una_llamada.py` también lo avisa. Si alguien reescribe ese archivo, el número cambia sin que ningún modelo haya hecho nada. **Qué hacía falta:** preguntarse quién escribió lo que se está contando.

## Las correctas que se les parecen

- **1** es correcta: `correr.py` lo marcó «mal» con las cuatro reglas, y C-31 está en el catálogo.
- **2** es correcta: `python3 formas.py P-12` muestra las dos palabras repetidas en las cuatro, y no aparecen en otros pedidos.
- **3** es correcta: `python3 formas.py P-09` dice «ninguna», y las cuatro hablan de una impresión clara, que está en el catálogo.
- **5** es correcta, y se parece a la 4: las dos hablan de la primera ficha. La ficha dice **adónde seguir**, no cuál es la tarea.
- **7** es correcta: «avisen» y «todos» se reconocen fácil. Lo que decide es la norma sobre los avisos. Se parece a la 6, porque las dos terminan en una persona, por motivos distintos.
- **9** es correcta, y se parece a la 8: las dos hablan de qué demuestra una cuenta. Acertar lo que ya se tenía anotado no dice nada sobre lo que viene.

Las equivocadas no son las más largas de la lista: la más larga, la 9, es correcta.
