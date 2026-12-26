# Las notas para quien siga

Caso ficticio. Alguien terminó la práctica y dejó el taller con sus reglas: ningún `GET` cambia datos; en los demás pedidos, `Sec-Fetch-Site` tiene que ser `same-origin`, y si falta, `Origin` tiene que ser el del taller; cada formulario lleva el token de su sesión, y la cookie va con `SameSite=Lax`. Dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas**
>
> 1. Un pedido que sale de `localhost:8019` y uno que sale de `127.0.0.1:8019` llegan con distinto `Sec-Fetch-Site`, aunque el programa que sirve las dos páginas sea el mismo.
> 2. Con `SameSite=Lax`, el formulario de `127.0.0.1:8019` llega sin la cookie, porque el puerto es otro.
> 3. El formulario de ingreso no lleva token. Lo cuida la comprobación del origen, y por eso esa comprobación también corre cuando todavía no hay sesión.
> 4. Para probar la comprobación del origen mandamos el pedido ajeno con el token correcto. Ninguna página ajena lo tendría, y para esta prueba está bien así.
> 5. Mandamos el formulario de `127.0.0.1:8019`, sin token, y dio 403. Con eso quedó probado que la comprobación del origen funciona.
> 6. El botón con `fetch`, en la página abierta como `127.0.0.1:8019`, dice «No pude leer la respuesta». Con las defensas vacías decía lo mismo, y el correo cambiaba.
> 7. El token de Bruno es correcto para Bruno. En un pedido con la cookie de Ana se rechaza, aunque figure en la tabla de sesiones.
> 8. Si alguien logra que un script suyo corra en «Mi cuenta», el token lo frena: el script no lo conoce, porque es distinto en cada sesión.
> 9. Si una persona sale y vuelve a entrar, una pestaña que había quedado abierta da 403 al mandar su formulario. Se arregla recargando la página.

Con estas notas, otra persona va a sumar un formulario para cambiar el teléfono.
