# Cabeceras que le ponen límites al navegador

El laboratorio de la clase 7 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que muestra los comentarios sin escape y casi no manda cabeceras de seguridad. Necesitás Python 3.10 o posterior, un navegador y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller07`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las cabeceras van en `taller/cabeceras.py`; la falla está en `taller/templates/reparacion.html`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

`servir.py` escucha solo en `127.0.0.1:8018`, y `otra_pagina.py`, solo en `127.0.0.1:8019`. Esta copia no se publica en internet: tiene una falla a propósito. Las pruebas y el verificador usan el cliente de prueba de Flask y no abren ningún puerto.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** le hace trece pedidos, con respuestas 200, 303, 400, 403, 404, 405 y 500, y mira las cabeceras de cada una. En `script-src` acepta el nonce, solo o con `'strict-dynamic'`. En `frame-ancestors` acepta `'none'` y `'self'`. En `Referrer-Policy`, cualquier valor que no le mande la ruta a otro sitio. Comprueba también que el nonce cambie, que lo lleven tus scripts y que los comentarios salgan como texto.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace ocho cambios, de a uno, y con cada uno tiene que fallar alguna.

No abre un navegador: un «Todo bien» no dice que los botones anden, ni comprueba tus predicciones ni tus tablas.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol y validación en el servidor. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure`, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Si encuentra `chromedriver` o `geckodriver`, abre además la página en Chrome y en Firefox, sin ventana, en cada etapa de la práctica. Tiene las respuestas: no lo uses como referencia del ejercicio.
