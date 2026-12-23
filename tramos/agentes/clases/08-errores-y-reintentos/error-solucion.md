# Solución: las notas para quien siga con el programa

Las equivocadas son la **3**, la **5** y la **7**.

## Las tres equivocadas

**3. Dos tareas distintas pueden tener el mismo equipo y la misma acción.** **Evidencia y prueba mínima:** hacer que la clave sea `equipo + accion` y correr `python3 correr.py dos-iguales`. La mesa reconoce la segunda como repetida y queda una tarea, no dos. El modelo cierra igual diciendo que quedaron las dos. **Qué hacía falta:** buscar el caso donde lo igual es legítimo. En los demás no se nota la diferencia, y por eso la nota convence.

**5. `UNIQUE` no frena las claves que faltan.** SQLite considera cada `NULL` distinto de los demás. **Evidencia y prueba mínima:** la línea de la parte 4 que llama dos veces a `crear_tarea` sin clave deja las tareas 1 y 2. **Qué hacía falta:** preguntarse qué compara la restricción cuando no hay nada para comparar. Si la mesa quiere exigir la clave, la columna lleva también `NOT NULL`.

**7. «No aparece» quiere decir que no está ahora.** **Evidencia y prueba mínima:** `python3 correr.py tarde`. La pregunta por el estado da `null`, y después `python3 estado.py` muestra una tarea. **Qué hacía falta:** acordarse de la tercera historia, la del pedido que llega tarde. Lo que se le dice a la persona es «no se sabe».

## Las correctas que se les parecen

- **1** es correcta: se ve en `rechaza`, con un intento para E-9 y otro, pedido por el modelo, para E-3.
- **2** es correcta: el primer renglón de las dos salidas es igual. La diferencia está en la base, que el programa no ve.
- **4** es correcta: es el caso `corte`. Si la clave se guardara después de mandar, quedarían dos tareas.
- **6** es correcta, y es la pareja de la 7. «Ocupada» habla de ese intento, no de los de antes. Por eso `hacer_paso` recuerda si hubo algún timeout.
- **8** es correcta: en la parte 3, sin claves, `ocupada` ya dejaba una sola tarea. La promesa es de esta mesa; otra puede no hacerla.
- **9** es correcta: dos corridas distintas mandarían la clave `"1"`, y la mesa devolvería la tarea de la primera. Sirve acompañado de algo que nombre la corrida.

Las equivocadas no son las más largas de la lista: las más largas, la 2 y la 6, son correctas.
