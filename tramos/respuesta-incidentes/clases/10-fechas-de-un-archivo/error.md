# El informe sobre cuatro archivos

Caso ficticio. Iván encuentra en `guiones` otros cuatro archivos y le pide a un asistente un informe para Marta Quiroga, que dirige la radio. El informe está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** las fechas las contradicen, o no alcanzan para decirlas.

El disco es ext4, con `relatime`. Se miró el 6 de octubre de 2027 a las 12:00:00Z. Nadie comprobó el reloj de `guiones`. Las fechas:

| Archivo | Contenido | Metadatos | Acceso | Nacimiento |
| --- | --- | --- | --- | --- |
| `himno.txt` | 2021-05-25T09:00:00Z | 2027-10-05T20:10:33Z | 2027-10-05T20:10:33Z | 2027-10-05T20:10:33Z |
| `sorteo.txt` | 2026-08-12T10:30:00Z | 2027-10-05T23:15:02Z | 2026-08-12T10:30:00Z | 2026-08-12T10:30:00Z |
| `notas.txt` | 2027-10-05T21:00:00Z | 2027-10-05T21:00:00Z | 2027-10-05T21:05:00Z | 2027-08-02T14:00:00Z |
| `efemerides.txt` | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z | 2027-10-05T15:00:20Z |

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con el archivo y la fecha, y **la prueba mínima** que lo muestra: qué harías o qué mirarías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Informe sobre cuatro archivos de `guiones`**
>
> 1. Según el disco, el `himno.txt` que hay hoy nació el 5 de octubre, aunque la fecha de su contenido sea de 2021.
> 2. Sacar `himno.txt` de un `.tar` que lo guardaba con esa fecha de 2021 alcanza para dejar las cuatro.
> 3. Copiarlo con `cp`, sin opciones y sin nada más, no alcanza: la fecha de contenido sería la de la copia.
> 4. A las 23:15:02 del 5 de octubre alguien cambió el texto de `sorteo.txt`.
> 5. Cambiarle el nombre a `sorteo.txt` a esa hora, dentro de su carpeta, explica sus cuatro fechas. Cambiarle los permisos, también.
> 6. Nadie leyó `notas.txt` entre las 21:05 del 5 y el momento en que se miró el disco.
> 7. `efemerides.txt` se escribió a las 15:00:20: sus cuatro fechas se confirman entre sí.
> 8. Las cuatro fechas de `efemerides.txt` también quedan así si se copió un archivo más viejo con `cp`, sin opciones.
> 9. Con estas fechas solas no se puede decir quién usó `guiones` el 5 de octubre.

Con este informe, Marta va a decidir si declara un incidente.
