# La guía de la radio

Caso ficticio. Quien armó el sistema del barco y la base deja esta guía para la próxima temporada. Para acordar secretos usan ML-KEM-768. En el depósito queda una radio vieja, que usa Diffie-Hellman con números grandes. Los mensajes van con cifrado autenticado. La guía está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra. Puede ser un comando del laboratorio o un paso que harías en papel, con lo que esperás que dé. Para las correctas, escribí qué las sostiene.

> **Guía de la radio**
>
> 1. En la radio vieja, el secreto no viaja nunca: cada parte lo calcula con su número guardado y la clave pública de la otra.
> 2. Con ML-KEM-768, el barco y la base publican una clave cada uno, y el secreto sale de combinarlas.
> 3. Si el primer mensaje que manda el barco no abre, puede ser que el encapsulado se haya dañado en el camino, aunque la base no haya visto ningún error al abrirlo.
> 4. Quien escuchó un intercambio de la radio vieja tiene a la vista todo lo que hace falta para buscar el secreto. Lo que lo frena es cuánto tardaría.
> 5. La huella de la base se puede leer en voz alta con gente delante: que la oigan no debilita nada.
> 6. Para comprobar la clave de la base alcanza con que ella mande la huella por la misma radio, si coincide entera con la que calcula el barco.
> 7. Si la base cambia su clave pública, hay que volver a comparar la huella, aunque la anterior se haya comprobado bien.
> 8. Lo que se mandó con la radio vieja y alguien grabó podría abrirse dentro de unos años, aunque hoy nadie pueda.
> 9. Cuando los mensajes abren bien en los dos sentidos, el barco y la base saben que acordaron el secreto entre ellos.

Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
