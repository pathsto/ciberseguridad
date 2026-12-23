# Las notas para quien siga

Caso ficticio. Alguien terminó la práctica con las reglas del taller: identificador nuevo al entrar, 30 minutos sin uso, 8 horas en total, la salida borra la sesión de ese navegador y el cambio de contraseña borra todas las de la cuenta y abre una nueva. La cookie de producción lleva `__Host-`, `Secure`, `HttpOnly`, `SameSite=Lax` y `Path=/`. Dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas**
>
> 1. Si Ana sale en la notebook, la sesión que tenía abierta en su teléfono no se corta. Es una decisión de este taller y no un olvido: otra aplicación podría cerrar todas.
> 2. La base guarda huellas, así que una copia de la cookie ya no sirve para entrar.
> 3. Con la cookie firmada, una copia hecha antes de entrar no servía después del ingreso. Con la tabla como venía, sí servía: el cambio a la tabla empeoró ese momento.
> 4. Una copia que se usa cada 20 minutos no vence por falta de uso. Si nadie termina la sesión antes, la corta el tiempo total.
> 5. La prueba de `Secure` lee la cabecera. No muestra qué hace un navegador con ella.
> 6. Al salir, la respuesta borra la cookie del navegador. Con eso alcanza para que la sesión termine; borrar la fila solo ahorra lugar.
> 7. Al cambiar la contraseña, el navegador que la cambió recibe un identificador nuevo, para que una copia del anterior tampoco entre.
> 8. Una fila vencida puede seguir en la tabla y no permitir entrar: la consulta mira las fechas.
> 9. Para probar el tiempo total adelanté el reloj 9 horas de una vez y Ana no entró. Si alguien saca esa regla, esta prueba avisa.

Con estas notas, otra persona va a sumar un botón «salir de todos lados».
