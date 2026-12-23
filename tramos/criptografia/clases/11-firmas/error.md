# La guía para instalar otro agente

Caso ficticio. El consorcio va a poner un segundo agente, `riego-sur`, y alguien le pidió a un asistente una guía. El agente funciona como el que completaste en el laboratorio: comprueba con la lista, para el uso «orden», y después mira destinatario, vencimiento y número. Las órdenes se firman con ML-DSA, usado como viene en la biblioteca. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para `riego-sur`**
>
> 1. Si un programa intermedio cambia los espacios del texto, la firma no pasa, aunque la orden diga lo mismo.
> 2. La misma orden lleva siempre la misma firma: para no cumplirla dos veces, guardá las firmas que ya viste.
> 3. La lista de claves permitidas la puede leer cualquiera, pero quien pueda cambiarla puede dar órdenes.
> 4. Una orden puede pasar todos los controles y ser una mala orden, porque Irene se equivocó de compuerta.
> 5. Quien copie la clave privada de Irene puede dar órdenes nuevas, y el agente no va a notar la diferencia.
> 6. Quien se meta en un agente puede firmar órdenes nuevas a nombre de Irene, porque ahí está su clave.
> 7. Si Bruno deja el consorcio, alcanza con que devuelva su clave privada: así sus órdenes no pasan más.
> 8. Un simulacro no sirve como orden, aunque tenga el mismo texto y esté firmado con la misma clave.
> 9. Cuando una firma no pasa, el resultado no dice si hubo un cambio en el texto, otra clave u otro uso.

Quien instale el agente va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
