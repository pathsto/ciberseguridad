# Dos páginas que se entienden y se usan

El laboratorio de la clase 2 de Desarrollo de software y web. Necesitás un navegador, un editor de texto y Python 3.10 o posterior. No hace falta `sudo`, conexión, un servidor ni instalar nada. Los casos y los datos son ficticios.

1. Copiá los archivos de `inicial/` a una carpeta tuya, por ejemplo `web02`, y trabajá ahí. La práctica dice qué es cada uno.
2. Escribí `arreglos.html`, `nuevo.html` y `estilos.css`, y completá la función de `revisar.py`.
3. Hacé las cuatro pruebas a mano: sin estilos, con el teclado, tocando cada etiqueta y a 320 píxeles.
4. Corré `sh check.sh CARPETA`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

El verificador lee los archivos y cuenta. Mira lo que pide la práctica: idioma, `charset`, `viewport`, título, encabezados, tabla, campos con su `<label>`, botón, hoja de estilos y consulta de medios. También prueba `campos_sin_etiqueta` con cuatro casos; para eso ejecuta tu `revisar.py`. Acepta una etiqueta unida con `for` o una que envuelve a su campo.

Cada renglón empieza con `bien`, con `FALLA` o con `MIRÁ`. `MIRÁ` no es una falla: avisa que hay algo que solo se puede decidir mirando. El verificador no abre un navegador, así que no hace ninguna de las cuatro pruebas y no nota dos etiquetas cruzadas.

Mantenimiento: `sh probar.sh` arma las páginas publicadas en la clase, en español y en inglés, y comprueba que `check.sh` las acepte, junto con otras versiones válidas, y rechace las que no cumplen. Si encuentra Chrome o Firefox con su programa de WebDriver, también las usa ahí y compara lo que midió con lo que dice la solución; si no los encuentra, lo avisa. Tiene las respuestas: no lo uses como referencia del ejercicio.
