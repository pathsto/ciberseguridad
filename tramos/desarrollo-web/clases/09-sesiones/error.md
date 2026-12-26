# La nota sobre las sesiones

Caso ficticio. Dante terminó la entrada y la salida de los arreglos, igual que en la práctica. Deja esta nota para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Las sesiones de los arreglos**
>
> 1. En la tabla no hay ningún token: está su SHA-256, y con eso alcanza para reconocer al que llega.
> 2. Entrar dos veces con la misma cuenta deja dos filas, y salir de una sesión no cierra la otra.
> 3. Con `HttpOnly`, un programa que no sea un navegador no puede usar la cookie.
> 4. Con `HttpOnly`, un navegador que lo respeta no le muestra la cookie al JavaScript de la página.
> 5. Una sesión vencida no entra, aunque su fila siga en la tabla.
> 6. Si bajamos `MINUTOS_DE_SESION` a 60 y reiniciamos, las sesiones ya abiertas pasan a durar una hora.
> 7. `test_salir` falla si alguien cambia por error la línea del `DELETE` por `pass`.
> 8. Con `SameSite=Lax`, la defensa contra CSRF queda completa.
> 9. Quien tenga una copia de la base puede probar contraseñas comunes contra los hashes, aunque cada cuenta tenga su salt.

Quien reciba la aplicación va a seguir esta nota al pie de la letra: lo que no corrijas, lo va a creer.
