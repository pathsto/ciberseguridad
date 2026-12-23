# La nota de Ismael

Caso ficticio. Ismael programó la recuperación de cuentas del taller y deja esta nota para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una cuenta, una corrida del laboratorio o un caso, con lo que esperás ver. Para las correctas, escribí qué las sostiene.

En toda la nota, «la búsqueda» es la del laboratorio, ya comprobada con `comprobar.py`.

> **Tokens: lo que hay que saber**
>
> 1. Adivinar un `secrets.token_hex(16)` o un `secrets.token_urlsafe(16)` cuesta lo mismo, aunque uno tenga 32 caracteres y el otro 22.
> 2. Ponerles `BDN-` adelante a todos los tokens del taller no los hace más difíciles de adivinar.
> 3. Si la búsqueda recorrió por segundos toda una ventana y no encontró el token, ese token no salió de `con_semilla` con un segundo de esa ventana.
> 4. Un enlace con 128 bits de `secrets` puede quedar sin vencimiento: ya nadie lo adivina.
> 5. Si el token se hace con SHA-256 de la hora en segundos, quien ataca prueba tantos valores como si se usara la hora sola.
> 6. Con códigos de seis dígitos y un tope de 100 fallos por cuenta, quien prueba en 10.000 cuentas tiene una chance en 10.000 de entrar en alguna.
> 7. Con ese mismo tope, quien prueba 100 códigos distintos contra una sola cuenta tiene una chance en 10.000 de entrar.
> 8. Un token que la búsqueda por segundos no encuentra es un token que no depende de la hora.
> 9. Agregarle un bit a un token elegido al azar duplica la cantidad de valores que hay que probar para recorrerlos todos.

Quien reciba esta nota va a revisar otros sistemas con ella en la mano.
