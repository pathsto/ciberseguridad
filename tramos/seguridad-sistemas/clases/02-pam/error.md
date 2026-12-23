# La guía para el servicio del horno

Caso ficticio. Úrsula le pidió a un asistente una guía corta para pasar el archivo de la práctica al servicio nuevo del horno. Este es el archivo:

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=3 unlock_time=600
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  required       pam_unix.so
```

La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada una, decidí si es correcta. Para las equivocadas, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando de la práctica y qué esperás que dé. Para las correctas, qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para el servicio del horno**
>
> 1. Con la cuenta vencida, la contraseña correcta pasa las reglas `auth` y queda afuera en la 6.
> 2. Aunque la 2 se escriba antes que la 1, una contraseña incorrecta se sigue rechazando.
> 3. Podés sacar la 3: la 1 ya trae `deny=3` y bloquea igual.
> 4. Si la 1 pasa a ser `requisite`, a una cuenta bloqueada ya no se le pide la contraseña.
> 5. A quien se va, bloqueale la contraseña con `usermod --lock`: eso le cierra la cuenta.
> 6. Dos cuentas con la misma contraseña pueden tener hashes distintos en `/etc/shadow`.
> 7. Un ingreso bueno borra los fallos anotados.
> 8. Para probar el bloqueo, fallá cuatro veces: si la cuarta se rechaza, funciona.
> 9. Alguien que no sabe la contraseña de una cuenta puede dejarla bloqueada diez minutos.

Quien arme el servicio va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
