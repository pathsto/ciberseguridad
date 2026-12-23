# Las notas sobre las dos puertas

Caso ficticio. Alguien arregló el ingreso y la recuperación del taller con las reglas de las partes 2, 3 y 4 de la práctica, y dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué mandarías o mirarías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. `ana` y un nombre inventado reciben el mismo código y la misma página. También hay que mirar cuántos hashes se calculan: si solo pasa con `ana`, la demora puede distinguirlas.
> 2. Como se cuenta por nombre escrito, el límite también frena a quien prueba una sola contraseña en mil cuentas.
> 3. Mientras dura la espera no entra ni la clave buena. Si entrara, alguien podría seguir probando durante la espera y la correcta le abriría igual.
> 4. Los intentos hechos durante la espera no la alargan. Si la alargaran, alguien que no para de probar podría dejar a `ana` afuera todo el tiempo que quisiera.
> 5. En la base está el SHA-256 del token, y no un hash lento como el de las claves. Alcanza porque el token son 32 bytes al azar: no está en ninguna lista y no se puede recorrer entero.
> 6. El enlace vence a los 30 minutos. La prueba adelanta el reloj simulado 31 y comprueba que la clave no cambió, así que no hace falta esperar media hora para correrla.
> 7. Como el enlace vence a los 30 minutos, no hace falta gastarlo cuando se usa.
> 8. Pedimos un enlace con otra dirección en la cabecera `Host`, y el mensaje salió con la de la configuración. Con eso queda probado que esa cabecera no decide adónde lleva el enlace.
> 9. Al pedir un enlace, la página dice lo mismo para `ana` y para un nombre inventado. Eso muestra que para el inventado no se escribió ningún mensaje.

Con estas notas, otra persona va a sumar el segundo factor y a mandar los mensajes por correo.
