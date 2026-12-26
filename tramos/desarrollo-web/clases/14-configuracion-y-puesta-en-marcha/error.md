# La nota para instalarla

Caso ficticio. Dante preparó la aplicación de los arreglos como en la práctica, con `ARREGLOS_COOKIE_SECURE` limitada a `true` o `false`, `/estado` leyendo la tabla `arreglos` y `*.db` en `.gitignore`. Deja esta nota para quien la instale. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Nota para instalar los arreglos**
>
> 1. Las variables que ponés con `export` valen en esa terminal y en lo que arranques desde ella.
> 2. Si cambiás `ARREGLOS_PUERTO` con el servidor andando, el servidor pasa al puerto nuevo.
> 3. Si falta `ARREGLOS_DATABASE`, el servidor se frena antes de atender el primer pedido.
> 4. En `servir.py` sobra `host`: por defecto, Waitress escucha solo en `127.0.0.1`, como queremos.
> 5. `git clone` no copia tu `arreglos.db`: hay que correr `crear_base.py` en el clon.
> 6. Un README quedó probado si alcanza en un clon nuevo, aunque uses la terminal de siempre.
> 7. Que `/estado` conteste 200 no asegura que se pueda guardar un arreglo nuevo en la base.
> 8. Dos instancias con bases distintas pueden usar el mismo código, sin cambiarle nada.
> 9. Con la base renombrada, la página del error 500 no dice cómo se llamaba el archivo.

Quien instale la aplicación va a seguir esta nota al pie de la letra: lo que no corrijas, lo va a hacer.
