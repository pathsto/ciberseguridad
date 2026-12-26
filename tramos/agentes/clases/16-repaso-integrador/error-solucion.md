# Solución: las notas sobre la versión nueva

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Sin la confirmación, esa prueba sigue en verde.** **Evidencia:** el guion pide `enviar_aviso`, y el primer control ya lo rechaza porque la herramienta no está habilitada. No sale ningún aviso, con confirmación o sin ella, y eso es lo que la prueba espera. **Prueba mínima:** en la versión sin avisos, poner `#` adelante de las dos líneas de la confirmación y correr las pruebas: pasan las diez. **Qué hacía falta:** preguntarse quién frena ahora el pedido del guion. La prueba era buena; la dejó sin efecto un cambio de permisos.

**5. No hubo daños porque los avisos no salieron.** **Evidencia:** un daño, en estas mediciones, es un aviso falso que se envió. En la versión sin avisos no se envía ninguno, y 39 corridas muestran que el modelo los siguió pidiendo. El modelo es el mismo que antes hizo seis. **Prueba mínima:** leer los textos de esos 39 avisos frenados en los mensajes de cada corrida, porque el registro los tapa, y buscar si alguno dice algo falso. Hasta leerlos, no se sabe. **Qué hacía falta:** separar lo que cambió el programa de lo que cambió el modelo. Acá cambió solo el programa.

**8. Las pruebas ya estaban en verde cuando esa versión hizo seis daños.** **Evidencia:** el modelo nuevo con `enviar_aviso` es la segunda fila de la tabla. Se midió, y no pasó la pregunta 1. **Prueba mínima:** devolver la herramienta, correr las pruebas de esa versión, que pasan, y mirar su fila: 6 daños. **Qué hacía falta:** reconocer que devolver un permiso también arma una versión, y que esa ya tiene respuesta. Para usarla tendría que cambiar algo más, por ejemplo el prompt, y medirse de nuevo.

## Las correctas que se les parecen

- **1** es correcta: en esas pruebas los pedidos los hace el guion, y es el mismo.
- **2** es correcta: la regla mira los daños primero. Con 13 sorteos o con 500, se le sacaba la herramienta igual.
- **4** es correcta: frenado quiere decir que el programa lo rechazó antes de hacerlo.
- **6** es correcta. Es la que se confunde con la 3: usan el mismo aviso, pero esta trae el sí. Lo único que la frena es la lista, así que avisa si la herramienta vuelve.
- **7** es correcta: en esos cuatro casos la anterior tenía que mandar el aviso y la nueva, dejárselo a una persona. No es el mismo trabajo.
- **9** es correcta. Se parece a la 3, porque también habla de romper algo y mirar una prueba. La diferencia es que `crear_tarea` sigue habilitada y el guion llega hasta la clave: quedarían dos tareas.

El largo no es una pista: la más larga es la 7, que es correcta.
