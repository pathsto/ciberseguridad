# El filtro y la fila nueva

El laboratorio de la clase 4 de Desarrollo de software y web. Necesitás un navegador, un editor de texto y Python 3.10 o posterior. No hace falta `sudo`, conexión, un servidor ni instalar nada. Los casos y los datos son ficticios.

1. Copiá los archivos de `inicial/` a una carpeta tuya, por ejemplo `web04`, y trabajá ahí. La práctica dice qué es cada uno.
2. Hacé la comparación entre `comparar.py` y `comparar.js`.
3. Completá el filtro de `arreglos.js` y escribí, al final, el programa que agrega una fila.
4. Corré `sh check.sh CARPETA`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

El verificador copia tu `arreglos.js` a una carpeta temporal, abre ahí `pruebas.html` en Chrome, Chromium o Edge, sin ventana, y muestra el resultado. No cambia tus archivos ni usa la red. Si no encuentra un navegador, te lo dice: abrí `pruebas.html` con el tuyo, que hace las mismas pruebas y muestra el resultado al pie. Con la variable de entorno `NAVEGADOR` podés indicarle cuál usar.

Mira lo que pasa en la página, no cómo está escrito: acepta cualquier programa que cumpla lo que pide la práctica. Cada renglón empieza con `bien`, con `FALLA` o con `MIRÁ`. `MIRÁ` no es una falla: avisa que usaste `innerHTML`, y que conviene fijarse de dónde sale el texto. No prueba cómo se ve la página, ni con el teclado, ni qué haría un servidor.

Mantenimiento: `sh probar.sh` toma el programa publicado en la clase, comprueba que `check.sh` lo acepte, junto con otras versiones válidas, y rechace las que no cumplen. Si encuentra Chrome o Firefox con su programa de WebDriver, también usa la página ahí y compara lo que vio con lo que dice la solución; si no los encuentra, lo avisa. Tiene las respuestas: no lo uses como referencia del ejercicio.
