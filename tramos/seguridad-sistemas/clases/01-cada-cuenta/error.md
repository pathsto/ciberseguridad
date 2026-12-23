# El instructivo de bajas

Caso ficticio. Irupé le pidió a un asistente un instructivo para dar de baja cuentas en los equipos del vivero, todos con Debian 13. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Instructivo de bajas**
>
> 1. Si `passwd -S` muestra una `L`, la contraseña está bloqueada; falta mirar si la cuenta tiene otra entrada.
> 2. Si `passwd -S` muestra una `P`, la cuenta igual puede estar cerrada: eso lo dice `chage -l`.
> 3. Con `sudo usermod -e 1 nombre` la persona queda afuera en el momento, aunque haya dejado una sesión abierta.
> 4. Si alguien trabaja hasta el viernes 12, la fecha que va en `chage -E` es la del viernes 12.
> 5. Cambiar la shell por `nologin` no es lo mismo que cerrar la cuenta.
> 6. Los archivos de una cuenta se buscan antes de borrarla, porque después `find -user` ya no reconoce el nombre.
> 7. Los archivos que quedan de una cuenta borrada no pasan a manos de ninguna cuenta que se cree después.
> 8. Mostrar solo los UID desde 1000 puede ocultar la cuenta de un servicio.
> 9. Si una cuenta está bloqueada y vencida, para que vuelva a entrar con su contraseña hay que deshacer las dos cosas.

Quien haga las bajas va a seguir el instructivo al pie de la letra: lo que no corrijas, lo va a hacer.
