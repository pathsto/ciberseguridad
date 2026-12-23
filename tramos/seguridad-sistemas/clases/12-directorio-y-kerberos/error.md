# La hoja de bajas

Caso ficticio. La estación de mareas quiere una hoja para dar de baja a alguien, y Omar le pidió un borrador a un asistente. El reino es como el del laboratorio: MIT Kerberos, tickets de ocho horas que no se renuevan, y cada servicio mira el ticket y su propia lista en cada pedido. La hoja está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Hoja de bajas**
>
> 1. Con `-allow_tix` puesto, un `kinit` nuevo de esa persona falla, aunque sepa la contraseña.
> 2. Para comprobar un ticket, el servicio usa su propia clave: no hace falta que el KDC esté encendido en ese momento.
> 3. Un ticket de servicio dura ocho horas desde que se pide, aunque al inicial le quede media hora.
> 4. Sacar a la persona de la lista de `planillas` la frena en el próximo pedido a ese servicio, aunque su ticket siga vigente.
> 5. Para que los tickets viejos de `planillas` dejen de entrar, alcanza con agregar una clave nueva a su keytab.
> 6. Cuando `planillas` deja de aceptar la clave vieja, también quedan afuera quienes no se fueron, hasta que piden otro ticket.
> 7. Si `klist` muestra tickets vigentes, la cuenta de esa persona sigue habilitada en el KDC.
> 8. Si se apaga el KDC, quien ya tiene el ticket de `boyas` puede seguir entrando a `boyas` mientras no venza.
> 9. Que `planillas` compruebe quién es la persona no dice, por sí solo, si puede usar el servicio.

Quien dé la próxima baja va a seguir la hoja al pie de la letra: lo que no corrijas, lo va a hacer.
