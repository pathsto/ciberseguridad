# Las notas del orquideario

Caso ficticio. Quien hizo los ensayos de la práctica le dejó estas notas a la persona que va a cuidar las copias del orquideario. Los momentos y los archivos son los de la práctica. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué orden, sobre qué base o archivo, qué esperás y qué dio. Para las correctas, escribí qué la sostiene. Si no hiciste el tramo 2, usá `postgres/salidas.txt`.

> **Notas para cuidar las copias**
>
> 1. En el momento 1, `cp` dio las 600 plantas en la ronda 7, y eso no muestra que se pueda copiar así con el programa trabajando.
> 2. La copia hecha con `cp` en el momento 2 pasó `integrity_check`: sus filas son todas de un mismo momento.
> 3. En el momento 2, `VACUUM INTO` contestó que la base estaba trabada y no dejó ningún archivo a medio hacer.
> 4. `restaurada.db` y la base de SQLite de hoy tienen la misma cantidad de floraciones, aunque una floración está solo en la primera y otra solo en la segunda.
> 5. La primera restauración en PostgreSQL terminó con código 0, y aun así cinco órdenes habían fallado.
> 6. En `ensayo` faltaban permisos porque faltaban los roles: al crearlos en ese servidor, la base quedó completa.
> 7. Si una restauración con `ON_ERROR_STOP` y `-1` falla por la mitad, la base nueva queda sin las tablas que ya se habían creado.
> 8. `copia.sql` no trae las contraseñas de los roles, así que no importa quién lea ese archivo.
> 9. Si `restaurada.db` reemplazara a la base de SQLite de hoy, volvería una floración que alguien había borrado.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
