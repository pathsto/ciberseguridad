# El servidor no puede confiar en la pantalla

El laboratorio de la clase 2 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que guarda lo que le mandan sin comprobarlo. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller02`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. La falla está en `crear`, al final de `taller/reparaciones.py`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Esta copia no se publica en internet: guarda lo que llega a propósito.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** le manda envíos que tienen que entrar y envíos que no. Acepta el código 400 y el 422. Un costo cambiado se puede rechazar o reemplazar por el correcto.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace siete cambios, de a uno, y con cada uno tiene que fallar alguna.

Un «Todo bien» no comprueba tus predicciones ni tus explicaciones.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol y cabeceras de seguridad. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
