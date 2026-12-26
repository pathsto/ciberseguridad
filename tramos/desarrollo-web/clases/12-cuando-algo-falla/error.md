# La guía de las fallas

Caso ficticio. Noel terminó la aplicación de los arreglos, igual a la solución de la práctica, y deja esta guía para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta en esa aplicación. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de las fallas**
>
> 1. Un 404 no lleva número de caso ni se anota como falla: el programa contestó lo que tenía que contestar.
> 2. Si en el registro no hay ninguna falla, el agente recibió todas sus respuestas.
> 3. El traceback puede llevar al registro un dato de la base, aunque nadie anote el formulario.
> 4. Se puede sumar el formulario a lo que anota `anotar`: sin la cookie ni el token, no queda nada con lo que entrar.
> 5. El agente escribe la clave en `pendiente.json` antes del primer pedido, para repetir la misma si el programa se cierra.
> 6. Dos pedidos iguales sin `Idempotency-Key` dejan dos arreglos.
> 7. Un reintento con la misma clave devuelve el arreglo que ya estaba, aunque mantenimiento le haya cambiado el estado.
> 8. Si el agente recibe un 500, el programa se frenó y el arreglo no se guardó.
> 9. Dos cuentas pueden usar la misma clave sin recibir el arreglo de la otra.

Quien reciba la aplicación va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
