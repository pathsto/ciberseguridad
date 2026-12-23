# La guía para sumar la zona sur

Caso ficticio. La Liga va a abrir otra zona, con una autoridad intermedia `sur`, y alguien le pidió a un asistente una guía. Todo funciona como en el laboratorio: los mismos límites, los mismos scripts y una lista por autoridad que vale 7 días. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para la zona sur**
>
> 1. Un reloj en regla puede ser rechazado solo porque no trajo el certificado de `sur`.
> 2. Cuando `sur` corre `revocar.sh`, las mesas que miran su lista dejan de aceptar ese reloj.
> 3. La lista puede llegar por un correo común: si alguien le borra un renglón, la firma de `sur` no pasa.
> 4. Si copian la clave de un reloj, `sur` revoca su certificado y le firma otro para esa misma clave.
> 5. Ningún script impide que un reloj firme un certificado para otro: quien lo frena es la mesa.
> 6. Un reloj que `sur` emita por error con `CA:TRUE` va a ser rechazado, porque `sur` tiene `pathlen:0`.
> 7. La raíz se le entrega a cada mesa por un camino aparte, porque ninguna otra autoridad responde por ella.
> 8. Si `sur` se atrasa en publicar, una mesa que exige una lista vigente rechaza también relojes en regla.
> 9. Que `openssl verify` conteste `OK` no dice que haya mirado una lista de revocación.

Quien abra la zona va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
