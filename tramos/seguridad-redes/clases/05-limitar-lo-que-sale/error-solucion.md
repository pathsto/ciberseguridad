# Solución: la nota para el taller de tranvías

Las equivocadas son la **3**, la **7** y la **9**.

## Las tres equivocadas

**3. Configurar el proxy no obliga a usarlo.** Es una indicación que cada programa puede no tener o no seguir. **Evidencia:** en la semana, con el proxy andando, hubo una conexión directa a `192.0.2.143` y tres consultas a `203.0.113.9`. **Prueba mínima:** el pedido `directo TCP 192.0.2.143:443`. Con la regla del router, falla. Sin ella, el pedido sale, y la lista del proxy ni se entera. **Qué hacía falta:** preguntarse qué pasa con un programa que no hace caso.

**7. El servidor es del taller, y la pregunta sale igual.** Si no sabe un nombre, lo busca afuera, y el nombre preguntado llega a quien lo administra. Un dato puede ir escrito ahí. **Evidencia:** `tareas.txt` dice que ese servidor pregunta afuera lo que no sabe, y la línea `dns` de la lista no habla de nombres. **Prueba mínima:** `directo UDP 192.168.50.3:53` pasa, sea cual sea el nombre por el que se pregunta. **Qué hacía falta:** separar a quién se le pregunta de qué se le pregunta. Se corrige si ese servidor le contesta a `agente` solo nombres internos.

**9. El comodín permite más.** Vale para cualquier nombre que termine en `.barnices.example`, también para los que ninguna tarea usa. **Evidencia:** las tareas piden dos, `precios` y `archivos`. **Prueba mínima:** `proxy CONNECT foro.barnices.example:443` con cada lista. Con los nombres exactos falla; con `permite *.barnices.example 443` pasa. Además, un renglón lleva un solo puerto, y los dos nombres usan puertos distintos. **Qué hacía falta:** probar un nombre que no tenía que pasar, y no solo los dos que sí.

## Las correctas que se les parecen

- **1** es correcta: es lo que hace descartar por defecto. No dice que lo permitido sea inofensivo.
- **2** es correcta: el proxy reenvía sin interpretar. Habla de lo mismo que la 3, el proxy, pero de lo que ve y no de a quién obliga.
- **4** es correcta: es la tarea del 15. Cero apariciones en siete días no prueba que sobre.
- **5** es correcta: las dos están en `203.0.113.40`, y el proxy decide por el nombre que le piden. Lo que se hable adentro del túnel aceptado no lo ve.
- **6** es correcta: ese pedido es un `CONNECT` a un nombre que no está. Hecho directo, lo frena el router.
- **8** es correcta: en una semana puede no tocar una tarea mensual. Tampoco muestra si hay una línea de más.

Los atajos no sirven acá: las equivocadas no son las más largas ni las más cortas, y las dos que hablan de DNS, la 6 y la 7, no tienen la misma respuesta.
