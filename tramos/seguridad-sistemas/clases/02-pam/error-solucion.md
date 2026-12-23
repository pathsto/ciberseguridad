# Solución: la guía para el servicio del horno

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. La línea 1 mira; la que anota es la 3.** `deny=3` dice cuántos fallos bloquean, y sin la 3 no hay ninguno anotado. La contraseña incorrecta se sigue rechazando, por la 4, y eso hace que parezca que todo anda. **Prueba mínima:** sin esa línea, tres contraseñas incorrectas y después `sudo faillock --user ensayo`: la lista sale vacía. `bash check.sh` marca los casos de tres fallos. **Qué hacía falta:** preguntar quién escribe el dato que otra línea lee.

**5. Bloquear la contraseña no cierra la cuenta.** El `!` hace que ninguna contraseña coincida, y la regla `account` mira la fecha, que sigue igual. **Prueba mínima:** `sudo usermod --lock ensayo` y después `sudo pamtester practica-pam ensayo acct_mgmt`, que hace solo la segunda pregunta: contesta `account management done.` Quien se identifique de otra manera, por ejemplo con una clave de SSH, puede entrar. La página de `usermod(8)` lo avisa: para cerrar la cuenta hay que ponerle también una fecha. **Qué hacía falta:** separar las dos preguntas.

**8. Un cuarto intento incorrecto se rechaza siempre.** Con bloqueo o sin él, la contraseña está mal. La prueba no distingue los dos casos. **Prueba mínima:** hacer lo mismo con `servicios/1-basico`, que no bloquea nada: la cuarta también se rechaza. Para probar el bloqueo, el cuarto intento va con la contraseña **correcta**. **Qué hacía falta:** elegir una prueba que dé distinto si el bloqueo no está.

## Las correctas que se les parecen

- **1** es correcta: es el caso de la cuenta vencida de la parte 3 de la práctica. La 6 es la que mira la fecha.
- **2** es correcta: la 2 falla y se pasa por alto, y la 3 rechaza y corta. Lo que se rompe con ese orden es otra cosa: la contraseña correcta de una cuenta bloqueada. Por eso ese error es fácil de pasar por alto.
- **4** es correcta: `requisite` corta en la 1, y quien pide la contraseña es la 2.
- **6** es correcta: cada hash tiene su sal. Lo viste al poner dos veces la misma contraseña.
- **7** es correcta: lo hace la 5, después de que `auth` salió bien.
- **9** es correcta: alcanza con saber el nombre y fallar tres veces. La 8 y la 9 hablan las dos de fallar varias veces; una es una prueba que no prueba nada y la otra, un costo real.

Las equivocadas no son las más largas de la lista ni las más cortas.
