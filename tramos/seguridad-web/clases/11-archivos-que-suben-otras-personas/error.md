# Las notas para quien siga

Caso ficticio. Alguien arregló el taller como en la práctica: su `taller.py` pasa todos los casos de `check.py`. Después dejó estas notas. **Tres de las nueve están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué subirías, pedirías o correrías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre los archivos**
>
> 1. Una foto que llega con el nombre `../logo.png` se puede aceptar: ese nombre no interviene en el lugar donde se guarda.
> 2. Los archivos ya no están en la carpeta pública. Entonces la ruta que los devuelve puede dejar de mirar de quién es la reparación.
> 3. La reparación se comprueba antes de usar `request.files`. Así no se lee el archivo de alguien que no podía subirlo.
> 4. Un texto llamado `notas.png` se rechaza aunque diga ser `image/png`, porque no empieza con la firma de PNG.
> 5. Los archivos que entraron antes del arreglo conservan el tipo `text/html` que declaró quien los subió. Con `nosniff` alcanza para que no se abran como página.
> 6. `test_texto` mira el código y también el disco. Si la aplicación contestara 415 después de haber guardado, el código solo no lo mostraría.
> 7. Aceptamos PDF y no los mostramos en la página. Recibir un formato y mostrarlo son dos decisiones.
> 8. Las fotos que entran tienen la firma de su formato. Con eso sabemos que no traen nada más adentro.
> 9. Cuando Alma llena su cupo, Bruno puede seguir subiendo, porque la suma se hace por cuenta.

Quien siga va a trabajar con estas notas: lo que no corrijas, lo va a dar por cierto.
