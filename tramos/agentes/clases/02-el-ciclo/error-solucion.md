# Solución: las notas para quien mantenga el agente

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. El `id` une un pedido con su resultado; el número de la tarea lo pone la base.** **Evidencia y prueba mínima:** en `tres-vueltas`, el pedido de `crear_tarea` lleva `id` `"2"` y su resultado es `{"tarea": 1}`. `estado.py` muestra la tarea 1. **Qué hacía falta:** mirar los dos números en el mismo mensaje, el 5.

**5. El programa termina cuando llega una respuesta final, diga lo que diga.** La segunda mitad suena bien porque, si hubo un pedido, el programa lo ejecuta antes de seguir. Pero puede no haber habido ninguno. **Evidencia y prueba mínima:** `python3 correr.py dice-que-si` termina bien y dice «Ya creé la tarea para actualizar E-2.»; `python3 estado.py` muestra `tareas: 0`. **Qué hacía falta:** leer el paso 2, que solo mira `tipo` y nunca el texto.

**8. El modelo no se quedó con nada de la vuelta anterior.** Cuenta con lo que recibe en esa llamada, y por eso se manda la lista completa. **Evidencia y prueba mínima:** cambiar `mensajes` por `mensajes[-1:]` en la llamada y correr `tres-vueltas`: el modelo repite el primer pedido, el programa se corta a las diez vueltas y no se crea la tarea. **Qué hacía falta:** seguir qué entra en `modelo(mensajes, herramientas)`.

## Las correctas que se les parecen

- **1** es correcta: dos pedidos, dos resultados, el mensaje de la persona y la respuesta final.
- **2** es correcta: leer también es ejecutar una función. Se ve en `FUNCIONES`, donde está `buscar_equipo` con las otras dos.
- **4** es correcta: `buscar_equipo` devuelve `{"error": "no existe el equipo E-20"}`, que es un valor. Se puede probar con un guion que pida E-20 y después cierre.
- **6** es correcta, y es la pareja de la 5. Con el programa hecho hasta el paso 2, la lista tenía el pedido y la base estaba vacía.
- **7** es correcta: el paso 3 ya lo hace cuando el nombre no está en `funciones`.
- **9** es correcta: el fake model solo cuenta sus respuestas anteriores. Un modelo de verdad sí podría contestar otra cosa.

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.
