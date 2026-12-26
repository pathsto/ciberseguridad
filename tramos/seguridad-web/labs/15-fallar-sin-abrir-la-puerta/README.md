# Fallar sin abrir la puerta

El laboratorio de la clase 15 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que falla mal en tres lugares y anota de más. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas, las claves y los datos son inventados.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller15`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las fallas están en `permisos.py`, `trabajo.py`, `errores.py` y `registro.py`, adentro de `taller/`.
4. `python3 provocar.py` provoca las tres fallas en un taller temporal y muestra qué quedó.
5. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Esta copia tiene fallas a propósito: no se publica en internet.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** carga listas de autorizadas que no se pueden leer, hace fallar cada paso de una operación, busca datos internos en las páginas de error y lee el registro. Acepta otras maneras de cumplir las reglas de la práctica: una transacción con `with con:` o con un solo `commit`, la hora terminada en `+00:00` o en `Z`, o un mensaje propio cuando no hay repuestos.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace once cambios, de a uno, y con cada uno tiene que fallar alguna. Si la aplicación todavía tiene algo para corregir, esta parte espera.

Un «Todo bien» no comprueba tu tabla ni tus explicaciones, y no dice que no haya otras fallas.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol, validación al cargar una reparación y cabeceras de seguridad. Suma una tabla, `repuestos`, y la columna `autorizadas` en las reparaciones. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas en los dos idiomas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses de guía para el ejercicio.
