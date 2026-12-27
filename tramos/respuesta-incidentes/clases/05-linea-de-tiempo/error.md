# El informe para Marta

Caso ficticio. Iván le pide a un asistente un informe sobre la madrugada del 23. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las fuentes las contradicen, o no alcanzan para decirlas.

Usá lo que sacaste de la imagen: `cronologia.csv`, `auth.log`, `cron.log`, `dpkg.log`, el historial y `cambios.txt`. Si no lo tenés a mano, está todo en `ejemplo/sleuthkit.txt`, en el laboratorio. Las horas del informe van en UTC.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su fuente y su renglón, y **la prueba mínima** que lo muestra: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe sobre la computadora `cabina`**
>
> 1. El 23 de junio, el primer ingreso aceptado de la cuenta `turno` es de las 05:13:05 y viene de 203.0.113.45.
> 2. La sesión que se abrió con ese ingreso duró 28 minutos y 5 segundos: el mismo registro muestra cuándo se cerró.
> 3. `actualizar.sh` ya estaba en este disco en marzo de 2025: es su fecha de contenido.
> 4. El archivo de tareas de `turno` que hay en la imagen se creó a las 05:24:02: es su fecha de creación.
> 5. La tarea lanzó `actualizar.sh` una sola vez, a las 05:30:01: es su única fecha de acceso.
> 6. Los 180 archivos de `iconos-cabina` cambiaron entre las 09:40:05 y las 09:40:40, y `dpkg.log` muestra que en ese primer segundo empezó una actualización de ese paquete.
> 7. La lectura más nueva que quedó anotada de `miercoles.txt` es de un segundo después de su última edición.
> 8. Desde la revisión del 22, `miercoles.txt` se cambió una sola vez, a las 11:04:44: no tiene otra fecha de contenido.
> 9. Lo que hay en esta imagen no alcanza para decir de dónde salió la contraseña.

Con este informe, Marta va a decidir qué se cambia primero y qué se le cuenta al resto de la radio.
