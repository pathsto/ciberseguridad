# Las notas para quien cuide la mapoteca

Caso ficticio. Quien armó los permisos de la mapoteca le dejó estas notas a la próxima persona. La base tiene los permisos de la solución de la práctica: `agente` lee `mapas`, `pedidos` y `socios_sin_telefono`, y puede agregar pedidos con `mapa` y `socio`; `lectura` lee lo mismo y no cambia nada; `aplicacion` lee `mapas`, y lee, agrega y cambia `socios` y `pedidos`. `propietario` es el dueño de todo. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: con qué rol, qué instrucción y qué código esperás. Si no tenés la máquina virtual, buscá la prueba en `salidas/`; si no está, escribí cuál harías y qué código esperás. Para las correctas, escribí qué la sostiene.

> **Notas sobre los permisos**
>
> 1. `lectura` ve los nombres de los socios aunque no tenga ningún permiso sobre la tabla `socios`.
> 2. El agente no puede aprobar un pedido que ya está, pero sí anotar uno nuevo que nazca aprobado.
> 3. Con `aplicacion`, un `UPDATE` sobre el pedido 99, que no existe, da `UPDATE 0`: el permiso para cambiar pedidos está.
> 4. Con `aplicacion`, un `DELETE` sobre ese mismo pedido 99 da `42501`, aunque no haya nada para borrar.
> 5. Si `propietario` crea mañana una tabla `multas` y no hace nada más, ninguno de los otros tres roles la puede leer.
> 6. Con `agente`, anotar un pedido para el socio 99 da error: le falta el permiso para trabajar con ese socio.
> 7. Pedirle la columna `telefono` a la vista da error, pero no `42501`: la vista no tiene esa columna.
> 8. Para que `lectura` deje de leer `pedidos`, basta con que `propietario` repita sus otros `GRANT` sin nombrar esa tabla.
> 9. Que `postgres` pueda borrar un pedido no dice nada sobre si el agente puede.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
