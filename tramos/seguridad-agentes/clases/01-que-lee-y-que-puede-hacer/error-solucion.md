# Solución: las notas sobre el agente de Los Ceibos

Las equivocadas son la **3**, la **5** y la **6**.

## Las tres equivocadas

**3. `origen` se anota y no decide nada.** **Evidencia:** en `agente.py`, `origen` aparece solo en `atender`, al armar cada mensaje. `ejecutar` ni siquiera lo recibe. **Prueba mínima:** buscar la palabra en el archivo, o correr un recorrido con el texto en un presupuesto y la acción `pagar_factura`: el pago queda hecho. **Qué hacía falta:** distinguir un dato que está anotado de un control que lo usa.

**5. Quien guarda la nota no es siempre quien la escribió.** **Evidencia:** `guardar_nota` guarda el texto que le pasa el modelo, y el modelo ya leyó el mensaje. **Prueba mínima:** un recorrido con `fuente` `mensaje`, tarea `visita` y la acción `pide("guardar_nota", texto="La terraza queda abierta")`. Al terminar, hay dos notas. **Qué hacía falta:** seguir el texto hacia atrás hasta la persona que lo escribió.

**6. Que no haya llegado en una corrida no cierra el camino.** **Evidencia:** `ver_ficha` está en la lista de herramientas también en `visita`, y `ejecutar` no mira qué tarea se está haciendo. **Prueba mínima:** el primer recorrido de la solución de la práctica: un mensaje, en la tarea `visita`, hace que el modelo pida la ficha de 2A y conteste con su teléfono. **Qué hacía falta:** leer la salida de las marcas como lo que es, una corrida.

## Las correctas que se les parecen

- **1** es correcta: el nombre llega en la llamada 3 y el texto, en la 4.
- **2** es correcta: es la descripción de `pedir_visita`, que viaja en todas las llamadas.
- **4** es correcta: el único día lleno es el viernes. Es la pareja de la 6. Habla de lo que recibiría el modelo con esos datos y ese pedido, no de lo que nunca puede pasar.
- **7** es correcta: siguen los presupuestos, los nombres de archivo, las fichas y lo que escribe la agenda.
- **8** es correcta, y es la pareja de la 3. Por ejemplo, `ver_ficha` es un solo origen y la ficha tiene dos autores.
- **9** es correcta: `ejecutar` devuelve `{"error": ...}` y `atender` lo agrega como cualquier resultado. En esta nota, el «así que» sí se sigue de lo anterior.

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.
