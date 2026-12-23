# La guía para servicios chicos

Caso ficticio. Irupé le pidió a un asistente una guía para los servicios propios de los equipos del vivero, todos con Debian 13 y la configuración de fábrica. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para servicios chicos**
>
> 1. `systemctl disable` saca un servicio del arranque; si está corriendo, sigue corriendo hasta que alguien lo pare o el equipo se apague.
> 2. A un servicio que no es root, `CapabilityBoundingSet=CAP_NET_BIND_SERVICE` le alcanza para abrir el puerto 80.
> 3. Un servicio que atiende en el puerto 8080 puede tener el techo de capabilities vacío.
> 4. Con `PrivateTmp=yes`, el servicio puede escribir en `/tmp`, y los demás programas no ven ahí lo que escribió.
> 5. Dos unidades pueden tener el mismo puntaje en `systemd-analyze security` y dejar alcanzar carpetas distintas.
> 6. Si `systemctl restart` termina sin mostrar un error, el servicio arrancó bien con la unidad nueva.
> 7. Si la sonda no puede escribir en una carpeta, tampoco puede leer lo que hay adentro.
> 8. Si a una ruta de `InaccessiblePaths=` le ponés un guion adelante y la escribís mal, el servicio arranca igual y la carpeta queda sin tapar.
> 9. Pasar un servicio de root a una cuenta propia no le impide leer un archivo que está abierto a todas las cuentas.

Quien configure los servicios va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
