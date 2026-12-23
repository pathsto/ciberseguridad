# La guía para el cartel de la otra orilla

Caso ficticio. En la esclusa van a poner un segundo cartel, con su propia clave, y alguien le pidió a un asistente una guía corta. Todo funciona como en el laboratorio: los mismos archivos y el mismo comando `nivel.sh`. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para el cartel de la otra orilla**
>
> 1. Los dos carteles pueden llevar el comentario `cartel`: `sshd` no lo mira para decidir quién entra.
> 2. Con `restrict`, quien robe la clave no consigue una terminal, y así no puede correr comandos.
> 3. Con `command` y sin `restrict`, quien robe la clave todavía puede reenviar puertos.
> 4. Con `expiry-time="20270401"`, el cartel ya no entra el 1 de abril de 2027 al mediodía.
> 5. Si hay una sesión abierta cuando se cumple esa fecha, `sshd` la cierra.
> 6. Para sumar el renglón del cartel nuevo no hace falta recargar el servidor.
> 7. `sshd -T` muestra los valores que está usando el servidor que atiende ahora.
> 8. Para retirar el cartel viejo y no el nuevo, se busca su renglón por la huella.
> 9. Con `PasswordAuthentication no`, el servidor todavía podría pedir una contraseña.

Quien instale el cartel va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
