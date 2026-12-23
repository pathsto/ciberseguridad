# La guía para revisar el próximo programa

Caso ficticio. El taller de campanas corrigió su programa de copias. Ahora el nonce y el salt salen del azar del sistema en cada copia, la frase pasa por Argon2id y los errores no se tapan. El programa viejo, con la clave escrita adentro, estuvo un año en una carpeta que ven quienes colaboran con el taller. La persona que hizo los arreglos deja esta guía. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra. Puede ser un comando del laboratorio o un paso que harías en papel, con lo que esperás que dé. Para las correctas, escribí qué las sostiene.

> **Guía de revisión**
>
> 1. Que una copia se cifre y se abra bien muestra que quien tiene la clave recupera el cuaderno. No dice nada de quien no la tiene.
> 2. Antes de corregir, corremos la prueba nueva. Si ya pasa, no nos sirve para mostrar esa falla.
> 3. Si pedimos diez mil códigos y no se repite ninguno, el generador sirve para secretos.
> 4. Cuando probamos que una copia alterada se rechaza, probamos también que la misma copia, sin tocar, abre.
> 5. Que nuestro `abrir` rechace los 81 casos `ModifiedTag` no nos dice si elegimos bien los nonces.
> 6. Al sacar la clave del código y ponerla en un archivo aparte, podemos dejar la misma: así las copias viejas siguen abriendo.
> 7. Si ciframos dos veces el mismo cuaderno con la misma fecha, los dos resultados salen distintos aunque el texto no haya cambiado, y los dos abren.
> 8. Para las copias con frase también vale SHA-256 con un salt al azar: la frase sola ya no abre nada.
> 9. Que el programa cifre bien no nos dice si la clave está en el código. Para saberlo, lo leemos. Y si le sacamos el archivo de la clave y cifra igual, la está sacando de otro lado.

Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
