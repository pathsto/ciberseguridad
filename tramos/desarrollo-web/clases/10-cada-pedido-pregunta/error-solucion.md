# Solución: las notas para quien siga

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Da 403, no 404.** Renata ve el arreglo 7: ocultarle que existe no tiene sentido. **Evidencia:** en la tabla, la fila `vive`, `cambiar_estado`, `propio` dice 403, y en `pedir_arreglo` la primera pregunta, si puede verlo, da que sí. **Prueba mínima:** `python pedir.py rsolis POST /arreglos/7/estado estado=cerrado`. **Qué hacía falta:** separar «no puede verlo» de «lo ve y no puede cambiarlo».

**5. El control la deja pasar.** Mira que la ruta figure y que la persona haya entrado. La acción `ver` está en `SOBRE_UN_ARREGLO`, así que le deja la pregunta a la ruta, y esa ruta no pregunta. **Evidencia:** en `controlar` no aparece ningún arreglo. **Prueba mínima:** sumar una ruta que traiga el arreglo con `base.filas`, ponerla en `RUTAS` con `ver` y pedir el 13 con la cuenta de Renata: llega 200. Después, borrarla. **Qué hacía falta:** preguntar qué sabe el control en ese momento.

**7. Prueba la función, no la aplicación.** Si la ruta no llama a `puede`, `test_funcion` pasa igual. **Evidencia:** al terminar la parte 3, `test_funcion` pasaba y el arreglo ajeno todavía se veía: es una de las diez filas que fallaron en la parte 4. **Prueba mínima:** en `ver_arreglo`, cambiar `pedir_arreglo(persona, "ver", numero)` por `base.filas("SELECT * FROM arreglos WHERE id = ?", (numero,))[0]` y correr las pruebas. `/arreglos/13` le muestra a Renata el arreglo de Ismael y falla `test_pedidos`; `test_funcion` sigue en verde. **Qué hacía falta:** fijarse qué código corre cada prueba.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 2: las dos hablan de Renata y de un 404, pero el 13 no lo puede ver. Los dos 404 salen del mismo renglón.
- **3** es correcta: el último renglón contesta por lo que nadie nombró, y el control le pregunta a la función por `listar`.
- **4** se parece a la 5 y es correcta: habla de una ruta que **no** figura. Ahí el control no pregunta nada más.
- **6** es correcta: decide el servidor. Un formulario de más molesta, pero no abre.
- **8** es correcta: sin una ruta que coincida, `request.endpoint` es `None` y el control deja que Flask conteste.
- **9** es correcta: `ver_formulario` y `cargar_arreglo` ya figuran con `cargar`. Lo que cambia es quién puede hacer esa acción: `puede` y su fila de la tabla, que pasa a decir que sí y 303.

Los atajos no sirven: la 5 y la 7 no están una al lado de la otra, hay parecidas donde las dos son correctas, como la 3 y la 4, y las equivocadas no son las más largas ni las más cortas.

> **Fuente:** qué pasa cuando `before_request` devuelve `None`, de la [API de Flask](https://flask.palletsprojects.com/en/stable/api/#flask.Flask.before_request), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El caso es propio, y las tres pruebas mínimas se corrieron en la prueba del laboratorio.
