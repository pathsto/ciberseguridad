# Solución: las notas para cancelar una visita

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. El motivo también es parte de la acción.** Es lo que van a leer los inscriptos. La comparación es de todos los argumentos, no del que parece principal. **Evidencia y prueba mínima:** en `cambia-la-hora` cambia solo el `texto`, el área es la misma, y el programa contesta «cambiaron los argumentos». **Qué hacía falta:** mostrar el motivo nuevo y preguntar otra vez.

**5. Usada no quiere decir hecha.** El programa la marca antes de ejecutar. Después la herramienta puede contestar un error, o cortarse el programa. **Evidencia y prueba mínima:** `empezar otra-area`, confirmar y `seguir`. La confirmación queda usada y la base dice `avisos: ninguno`, porque el área no existe. **Qué hacía falta:** mirar qué contestó la herramienta y si los mensajes salieron.

**8. Un sí no muestra que alguien haya leído.** El programa guarda dos letras, y no sabe qué pasó antes de que se escribieran. **Evidencia y prueba mínima:** con una acción esperando, corré `echo si | python3 confirmar.py`, que le pasa el «si» al programa sin que nadie mire la pantalla. Queda «Anotado: si.», igual que si la hubieras leído. **Qué hacía falta:** decir que hubo un sí para esa acción, y no más.

## Las correctas que se les parecen

- **1** es correcta: el plazo se cuenta desde que se muestra, no desde el sí. Venció a las 10:10.
- **3** es correcta y se parece a la 2: las dos hablan de un pedido que se ve distinto. En la 3 los datos son los mismos, y dos diccionarios con los mismos pares son iguales en cualquier orden.
- **4** es correcta: el calendario se rehace y los mensajes no vuelven. Además, les llegan a otras personas.
- **6** es correcta y se parece a la 5: las dos hablan de la marca de usada. La marca alcanza para no repetir; no alcanza para saber qué pasó.
- **7** es correcta: la lista es la de lo que sigue. Lo que falta en ella, espera.
- **9** es correcta: `confirmar.py` anota solo si o no. Y aunque se guardara otra cosa, `revisar` pide que la respuesta sea «si».

Las equivocadas no son las más largas de la lista: la más larga, la 4, es correcta.
