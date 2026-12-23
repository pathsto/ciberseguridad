# La guía para el segundo factor del panel

Caso ficticio. El centro de anillado va a sumar otro panel y alguien le pidió a un asistente una guía corta. El panel nuevo funciona como el del laboratorio: acepta el código del paso actual y el del anterior, una sola vez, y comprueba las passkeys con los mismos ocho pasos. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para el panel nuevo**
>
> 1. Quien copie la lista de secretos de los códigos puede calcular los códigos de esas cuentas.
> 2. Quien copie la lista de claves públicas de las passkeys no puede entrar con ella.
> 3. Si la firma pasa, el origen ya está comprobado, porque va adentro de lo firmado.
> 4. Un código mal escrito no gasta el código bueno: la persona puede corregirlo y entrar.
> 5. Un código escrito en una página falsa no le sirve a nadie, porque cambia cada 30 segundos.
> 6. Una respuesta de passkey guardada ayer no sirve hoy, aunque su firma siga pasando.
> 7. Para exigir presencia y verificación, aceptá solo las respuestas con banderas iguales a 5.
> 8. Si sacás ES256 de la lista, quien tenga una passkey ES256 va a tener que registrar otra, aunque la suya firme bien.
> 9. Si el panel ofrece un código a quien no puede usar su passkey, la página falsa puede pedir ese código.

Quien arme el panel va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
