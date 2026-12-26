# Un texto ajeno en cinco lugares

El laboratorio de la clase 6 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que muestra textos ajenos sin cuidar el lugar donde caen. Necesitás Python 3.10 o posterior, un navegador y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios, y el agente es simulado.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller06`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las fallas están en `taller/templates/reparacion.html`, `taller/templates/resumen.html`, `taller/static/pagina.js` y en `pagina` y `resumir`, de `taller/reparaciones.py`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` abre el taller en `127.0.0.1:8018`, con una base que se borra al cortarlo. **Esta copia no se publica en internet**: tiene fallas a propósito. Los textos de prueba solo intentan cambiar el título de la pestaña.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** carga textos con y sin signos en cada lugar, y mira que se lean igual y que la página no gane elementos ni atributos. En la foto se enlazan `https` y `http`, y nada más. A `pagina.js` lo lee y busca funciones que tratan un texto como HTML; no lo ejecuta, así que el comentario se comprueba en el navegador.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace siete cambios, de a uno, y con cada uno tiene que fallar alguna.

Un «Todo bien» no comprueba tus predicciones ni tus explicaciones.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol y cabeceras de seguridad. La política de contenido no limita los scripts, porque taparía las fallas de la clase. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Si encuentra Chrome o Firefox con su programa WebDriver, abre además cada página y mira el título; si no, avisa que esa parte no se probó. Tiene las respuestas: no lo uses como referencia del ejercicio.
