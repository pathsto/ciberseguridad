# La memoria del filtro

Caso ficticio. Quien armó el filtro de la carpintería dejó esta memoria para la próxima persona. La red, la tabla de diez filas y las reglas son las de las lecturas: están completas en `ejemplo/red.txt`, `ejemplo/tabla.txt` y `ejemplo/reglas.nft`, en el laboratorio.

**Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una corrida de `red.py` con una copia de un archivo, o el párrafo exacto de la guía. Decí qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Memoria**
>
> 1. Que una clienta no abra el panel de la sierra no lo decide una regla escrita. Lo decide la política de `forward`, por IPv4 y por IPv6.
> 2. La fila 8 se probó **por IPv4**, con el panel andando. Sin reglas, la clienta lo abrió; con reglas, quedó sin respuesta. Por esa familia, la frenó el filtro.
> 3. La fila 10 se probó con las reglas puestas y sin ningún SSH prendido en `banco`. Dio «rechazada». Es un no, así que la fila se cumple.
> 4. La regla de `established,related` de `forward` no lleva un apartado del §4.1 al lado, porque el §4.1 no explica cómo se reconoce una respuesta.
> 5. Las dos reglas de TCP 53 se pueden sacar: DNS usa UDP, y la tabla se cumple igual.
> 6. Si se saca `iifname "trabajo"` de la regla del panel por IPv4, deja de cumplirse la fila 8 por IPv4. Por IPv6 se sigue cumpliendo.
> 7. Que `banco` abra el panel no dice nada de si `sierra` puede empezar una conexión con `banco`. Son dos filas y las deciden cosas distintas.
> 8. Falta una regla que descarte `10.0.0.0/8` en `forward`: el §4.1.1 pide que las direcciones privadas no pasen por el firewall.
> 9. Dos computadoras del taller se pueden ver entre sí aunque la tabla no lo diga. Este filtro no puede impedirlo.

La próxima persona va a trabajar con esta memoria: lo que no corrijas, lo va a creer.
