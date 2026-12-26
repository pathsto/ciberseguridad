# La guía de las dependencias

Caso ficticio. Selva terminó la actualización de los arreglos, como en la práctica: siete paquetes fijados y con hashes, Flask 3.1.3, Werkzeug 3.1.9 y el límite del formulario en `app.py`. Deja esta guía para quien siga. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de las dependencias de los arreglos**
>
> 1. Con `Flask==3.1.2` como única línea, la versión de Werkzeug quedaba sin fijar.
> 2. Con las siete versiones fijadas y sin hashes, pip confiaba en el archivo que le daba el índice.
> 3. Si a un paquete le falta el hash, pip instala los demás y avisa cuál quedó afuera.
> 4. MarkupSafe puede llevar varios hashes: tiene un archivo para cada sistema y versión de Python.
> 5. Que un hash coincida dice que el archivo es el que anotamos, y no que esté libre de fallas.
> 6. Correr `pip install` en un entorno ya instalado vuelve a comprobar los hashes.
> 7. La línea de Flask 3.1.3 sobre `session` no cambia nuestras páginas: no la usamos.
> 8. De Werkzeug 3.1.8 a 3.1.9 cambia solo la última cifra: la aplicación contesta lo mismo.
> 9. Si deshacemos el commit de la actualización, el entorno sigue con las versiones nuevas hasta que se instale de nuevo.

Quien reciba la aplicación va a seguir esta guía al pie de la letra: lo que no corrijas, lo va a hacer.
