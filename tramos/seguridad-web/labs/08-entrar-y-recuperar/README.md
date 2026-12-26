# Entrar y recuperar la cuenta

El laboratorio de la clase 8 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que dice quién tiene cuenta, deja probar claves sin límite y manda enlaces de recuperación flojos. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller08`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las fallas están en `taller/cuenta.py`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Los mensajes se escriben en un archivo: no se manda ningún correo. Esta copia no se publica en internet: tiene fallas a propósito.

El verificador trabaja en una copia temporal, con bases y relojes propios. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** compara lo que se ve con una cuenta que existe y con una que no, y prueba el límite y los enlaces. Mira el costo de cada hash, no solo la cantidad. Acepta cualquier texto de aviso, cualquier forma de guardar el token que no lo deje a la vista, y rechazar o ignorar un nombre cambiado en el formulario.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace quince cambios, de a uno, y con cada uno tiene que fallar alguna.

Un «Todo bien» no comprueba tus predicciones ni tus explicaciones.

Qué trae esta copia y qué no: hay sesiones en la base, permisos por rol, validación de los formularios y cabeceras de seguridad. No trae archivos subidos, alta de cuentas ni segundo factor. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
