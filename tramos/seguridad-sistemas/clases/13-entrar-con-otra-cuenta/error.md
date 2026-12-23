# La guía para sumar otra aplicación

Caso ficticio. La federación va a sumar una aplicación más, `remos`, y alguien le pidió a un asistente una guía. `remos` va a comprobar los tokens de identidad con una función como la que completaste en el laboratorio, y su API se llama igual que ella. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para `remos`**
>
> 1. La clave pública del proveedor la puede ver cualquiera; lo que importa es que `remos` no la saque del propio token.
> 2. Si al leer un token aparecen el emisor y el destinatario correctos, lo hizo el proveedor.
> 3. Un proveedor puede firmar con la misma clave para dos organizaciones: por eso se compara el emisor aunque la firma pase.
> 4. El nonce lo inventa `remos` en cada intento de ingreso, y después lo compara con el que trae el token.
> 5. Un token sin vencimiento no pasa si a PyJWT se le piden algoritmo, emisor y destinatario.
> 6. Un destinatario escrito como lista, con `remos` como único nombre, vale lo mismo que escrito como texto.
> 7. Si el proveedor cierra la cuenta de alguien un minuto después de emitir su token, `remos` lo acepta igual en ese mismo intento de ingreso, mientras no venza.
> 8. Un token de acceso firmado por el proveedor y dirigido a `remos` también sirve para abrir la sesión.
> 9. Que un token pase todas las comprobaciones no dice si esa persona puede borrar reservas ajenas.

Quien arme `remos` va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
