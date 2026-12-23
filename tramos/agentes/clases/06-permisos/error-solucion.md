# Solución: las notas sobre los permisos

Las equivocadas son la **3**, la **6** y la **7**.

## Las tres equivocadas

**3. La lista dice qué se le ofrece al modelo, no qué puede escribir.** Un pedido es texto, y puede llevar cualquier nombre. **Evidencia y prueba mínima:** `python3 correr.py insiste`. La primera línea muestra las cuatro herramientas que recibe, sin `consultar_base`, y más abajo la pide. Lo que la frena es `decidir`. **Qué hacía falta:** separar pedir de ejecutar. Quien crea esta nota podría sacar el control 1 por innecesario.

**6. El permiso compara el área; el texto está en `LIBRES` y no se compara con nada.** **Evidencia y prueba mínima:** el aviso dice que E-2 ya quedó actualizado, y en la base nueva que arma `doce.py`, E-2 dice `faltan actualizaciones`. También se puede cambiar el texto por cualquier otro y correr `doce.py`: sigue saliendo `sí`. **Qué hacía falta:** preguntarse contra qué compara la función cada argumento.

**7. Lo que no está en la tabla se rechaza, esté o no en `FUNCIONES`.** **Evidencia y prueba mínima:** agregar una función `reiniciar_equipo` a `FUNCIONES`, sin tocar `PERMISOS`, y un guion que la pida: el resultado es un error, `reiniciar_equipo no se usa en una tarea de arreglo`. **Qué hacía falta:** mirar el control 1 de `decidir`, que rechaza lo que no está en la tabla. La nota sería cierta con una función que enumera lo prohibido, como el borrador de la sala de ensayo.

## Las correctas que se les parecen

- **1** es correcta: la lista sale de `PERMISOS`, según el tipo de tarea.
- **2** es correcta: el control 1 mira la herramienta antes que el equipo.
- **4** es correcta: `decidir` ni siquiera llega a mirar el texto SQL.
- **5** es correcta: el programa no ejecuta los tres pedidos, y no revisa la frase final. En la base no hay tareas nuevas.
- **8** es correcta, y es la situación inversa de la 7. En las dos manda la tabla: la usan `ofrecidas`, para armar la lista, y `decidir`, para contestar.
- **9** es correcta: esos dos solo leen y se permiten. Por eso `doce.py` muestra la decisión y la base en columnas separadas.

El largo no es una pista: dos de las más largas, la 4 y la 8, son correctas.
