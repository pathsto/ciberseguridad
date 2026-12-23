# Las notas para quien siga

Caso ficticio. Ulises terminó la aplicación de los arreglos, la misma de la práctica, con la tabla, la función, el control y las pruebas de la solución. Deja estas notas para quien siga. Están ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué pedido harías o qué renglón cambiarías, y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas sobre los permisos**
>
> 1. Renata recibe el mismo código y el mismo texto por el arreglo 13, que es de Ismael, y por el 99, que no existe en la base.
> 2. Si Renata manda un estado para el arreglo 7, que es suyo, recibe 404.
> 3. La cuenta `agente` no puede ver la lista, aunque la función `puede` no la nombra.
> 4. Si sumamos una ruta y nos olvidamos de ponerla en `RUTAS`, da 403 también a mantenimiento.
> 5. Una ruta que figura en `RUTAS` con la acción `ver` no puede mostrar un arreglo ajeno, llame o no a `pedir_arreglo`.
> 6. Si alguien vuelve a mostrarle a Renata el formulario del estado, el estado sigue sin cambiar cuando lo manda.
> 7. `test_funcion` alcanza para saber que `/arreglos/13` está cerrado para Renata.
> 8. `/no-existe` sigue en 404 después de activar el control.
> 9. Para que mantenimiento pueda pedir arreglos, hay que cambiar la función y la tabla, pero no la lista de rutas.

Quien reciba la aplicación va a seguir estas notas al pie de la letra: lo que no corrijas, lo va a hacer.
