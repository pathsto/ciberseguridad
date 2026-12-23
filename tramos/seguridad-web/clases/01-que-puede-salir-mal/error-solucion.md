# Solución: el informe sobre el taller

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Lo que impide que Nico asigne está en el servidor.** El formulario no aparece, es cierto. Pero la ruta contesta a cualquiera que mande el pedido, con formulario o sin él, y la que lo corta es `exigir_rol("coordinacion")`. **Prueba mínima:** `python pedir.py nico POST /reparaciones/2/asignar tecnico=nico costo=0` contesta 403 sin pasar por ninguna página. **Qué hacía falta:** separar lo que la pantalla muestra de lo que el programa comprueba. Si alguien borrara ese renglón de `app.py`, el formulario seguiría sin aparecer y Nico podría asignar.

**5. El 404 cierra un camino; hay otro.** Que `/reparaciones/2` conteste 404 es verdad. Que Ana no pueda llegar al correo no se sigue de ahí. **Prueba mínima:** `python pedir.py ana GET /exportar` contesta 200 y trae `beto@clientes.example`. **Qué hacía falta:** mirar el dato, no una sola ruta. La pregunta es por dónde más sale ese correo.

**8. «Completo» habla de tu tabla, no de la aplicación.** `rutas.py` mira que cada ruta tenga un requisito bien formado. No hace ningún pedido para probarlo. **Prueba mínima:** la misma de la 5. La tabla dice que solo coordinación baja el listado, y Ana lo baja. **Qué hacía falta:** leer qué controla el script. Lo dice él mismo en el último renglón: «Esto no dice si la aplicación los cumple».

## Las correctas que se les parecen

- **1** es correcta: `/salud` está en `PUBLICAS` y devuelve solo `"base": "responde"`.
- **2** es correcta: `visibles` incluye las que no tienen a nadie asignado. Así puede elegir cuál tomar.
- **4** es correcta: `resumir` llama a `buscar` antes de pasarle nada al agente, y `agente.py` no usa la base.
- **6** es correcta, y se parece a la 5: las dos hablan del mismo 404. Esta dice solo lo que muestra esa respuesta, que es igual para la 2 y para la 99.
- **7** es correcta: `despues` anota todas las respuestas, también los 403 y los 404. Si nadie entró, el lugar del nombre queda vacío.
- **9** es correcta: el límite cuenta por el nombre escrito, así que cualquiera puede gastar los intentos de Ana. La tabla de STRIDE que leíste en la parte 2 trae ese ejemplo en *Denial of service*.

Las equivocadas no son las más largas de la lista: la más larga, la 9, es correcta.
