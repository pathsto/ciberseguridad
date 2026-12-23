# La nota sobre claves

Caso ficticio. Rocío le pidió a un asistente una nota para quienes arman servicios en el vivero, en equipos con Debian 13 y la configuración de fábrica. La nota está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, con qué cuenta, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Nota sobre claves**
>
> 1. Una clave que va en los argumentos de un programa la puede ver cualquier cuenta del equipo mientras el programa corre.
> 2. `SetCredential=` entrega la clave como credencial, así que las demás cuentas no la ven.
> 3. Con `LoadCredential=` y una ruta, cualquier cuenta puede averiguar en qué archivo está la clave, y eso no le alcanza para leerla.
> 4. Si una clave aparece en un commit viejo y no en el último, quien clona el repositorio con todo su historial la recibe igual.
> 5. Con `LoadCredential=`, si reemplazás el archivo de la clave, el servicio usa la nueva en el pedido siguiente.
> 6. Si el servicio anda después de reiniciarlo con la clave nueva, la anterior ya no se acepta.
> 7. Una clave que el programa anotó en el registro la puede leer una cuenta del grupo `systemd-journal`, aunque no pueda abrir el archivo de la clave.
> 8. Retirar una clave hace que dejen de servir también las copias que no encontraste.
> 9. Con `LoadCredential=`, root puede leer la clave igual que antes.

Quien arme los servicios va a seguir la nota al pie de la letra: lo que no corrijas, lo va a hacer.
