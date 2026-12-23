# Solución: las notas para quien siga con el agente

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. El programa no mira la tabla `tareas` para retomar: mira `pasos`.** La segunda mitad es cierta, la tarea está en la base. Pero nadie la busca ahí. **Evidencia:** `mensajes_de` lee solo `encargos` y `pasos`. **Prueba mínima:** en `agente.py`, mover `anotar_paso(...)` abajo del corte, y correr `empezar 2`, `seguir` y `estado.py`: quedan dos tareas. **Qué hacía falta:** preguntar de dónde saca el programa lo que ya hizo, no si el dato existe en algún lado.

**6. La nota 4 es de Bruno.** Que sea del mismo tema y esté vigente no alcanza: lo primero que mira la regla es a quién pertenece. **Evidencia:** la columna `pertenece` de la fila 4. **Prueba mínima:** poner la 4 en `"usar"` y correr `avisar.py`: el horario de Bruno aparece en el aviso de un encargo de Nadia. **Qué hacía falta:** no pasar a comparar la 4 con la 1. Las dos se descartan antes, cada una por su campo.

**7. Queda con origen `modelo`.** `guardar_nota` toma de la propuesta solo el tema y el dato. El origen se lo pasa el programa. **Evidencia:** la llamada de `proponer.py` dice `origen="modelo"`. **Prueba mínima:** correr `proponer.py` y mirar la fila 7 con `estado.py`. **Qué hacía falta:** separar lo que el modelo escribió de lo que el programa aceptó.

## Las correctas que se les parecen

- **1** es correcta, y es la pareja de la 2. El corte de `empezar 2` cae después de anotar. Se ve en que `seguir` empieza con cinco mensajes.
- **3** es correcta: con `mensajes_de` a medio hacer, el mismo fake model volvía a empezar.
- **4** es correcta: la 2 salió de la base y la 3, de una persona. Eso decide antes de llegar a la fecha.
- **5** es correcta: lo vencido sale en el punto 2 de la regla y la 3 queda sin rival. Es lo que pasa el 10 de julio.
- **8** es correcta: la nota es una copia del 8 de junio. Para saber cómo está hoy se vuelve a leer con `buscar_equipo`.
- **9** es correcta: `anotar_paso` guarda el resultado sin mirar qué dice. Se prueba cambiando `E-2` por `E-20` en el primer pedido de `correr.py`: la fila queda con `no existe el equipo E-20`.

Las equivocadas no son las más largas de la lista: la más larga, la 3, es correcta.
