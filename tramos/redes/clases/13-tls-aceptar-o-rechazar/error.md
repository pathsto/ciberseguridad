# La guía para el próximo encargado

Caso ficticio. Quien cuidaba los servidores del club de remo se muda y deja esta guía. Los servidores son como los del laboratorio: usan TLS 1.3 sin ECH, leen su certificado una vez, al abrir, y los clientes comprueban siempre autoridad, fecha y nombre. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Ninguna prueba necesita apagar la verificación. Para las correctas, escribí qué las sostiene.

Alcanza con escribir el comando y lo que esperás. Si querés correrlo, armá todo de nuevo con `bash autoridad.sh`, copiá la línea `export` y abrí el servidor.

> **Guía para cuidar los servidores del club**
>
> 1. Alguien que copia los paquetes del wifi puede leer el nombre que pidió la tablet, pero no el certificado que le contestó el servidor.
> 2. Un certificado para `*.remo.test` sirve para `turnos.remo.test` y no para `hoy.turnos.remo.test`.
> 3. Si el cliente informa que el nombre no coincide, la fecha y la autoridad ya están bien: alcanza con corregir el nombre.
> 4. Un mismo certificado puede ser aceptado por un equipo y rechazado por otro en el mismo momento, sin que nadie toque el servidor.
> 5. Después de reemplazar el archivo del certificado, la prueba de que quedó bien es ver las fechas nuevas con `openssl x509`.
> 6. Cuando un cliente rechaza el certificado, el servidor no recibe ningún pedido HTTP, aunque la conexión TCP se haya abierto.
> 7. Quien copie el certificado de `reservas` no puede hacerse pasar por ese servidor, porque para completar el handshake le falta la clave privada.
> 8. En un apuro se puede usar un cliente sin verificación: el canal sigue cifrado, y el pedido lo lee solo nuestro servidor.
> 9. Antes de sumar una autoridad a la lista de los clientes hay que saber de quién es, porque van a aceptar lo que firme para cualquier nombre.

Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
