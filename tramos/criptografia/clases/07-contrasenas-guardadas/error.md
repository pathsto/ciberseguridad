# Cómo guardamos las contraseñas

Caso ficticio. Alguien escribió esta página para quien siga con la aplicación del taller de vitrales. Las contraseñas se guardan con Argon2id, con los valores de la guía y un salt por cuenta. El taller ya tiene mil cuentas. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías o qué cuenta harías, y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas sobre las cuentas**
>
> 1. El salt está en la tabla, a la vista, al lado de cada resultado. No es un descuido: hace falta para comprobar cada ingreso.
> 2. Probar una lista de diez millones contra las mil cuentas son diez mil millones de cálculos, porque cada una tiene su salt.
> 3. Con Argon2id y este costo, también queda protegido quien eligió `123456`.
> 4. Que dos cuentas tengan resultados distintos no quiere decir que sus contraseñas sean distintas.
> 5. La página bloquea una cuenta después de cinco intentos errados y le avisa a quien administra. Eso frena a quien prueba en la página, no a quien ya tiene una copia de la tabla y prueba en su máquina.
> 6. Esta noche un programa va a dejar cada registro viejo igual que si esa persona se registrara hoy, con el costo nuevo.
> 7. Un ingreso con la contraseña errada no modifica el registro, aunque su costo sea viejo.
> 8. En la oficina hicimos 60 cálculos por segundo: una lista de diez millones le lleva a cualquiera por lo menos 46 horas por cuenta.
> 9. En la misma tabla puede haber registros con costos distintos, y todas esas personas pueden entrar: el programa usa, para cada una, el costo que dice su registro.

Quien lea la página va a decidir con ella qué avisar si un día se pierde una copia: lo que no corrijas, lo va a creer.
