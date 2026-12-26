# La sesión: del ingreso a la salida

El laboratorio de la clase 9 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que no puede cortar una sesión. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller09`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. `python3 momentos.py` prueba una copia de la cookie en ocho momentos de la sesión.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Esta copia no se publica en internet: sus fallas son parte de la clase.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** entra, copia cookies, adelanta el reloj, sale y cambia la contraseña. Mira quién queda adentro y quién no. Acepta `SameSite` en `Lax` o en `Strict` y cualquier nombre de cookie que empiece con `__Host-`.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace trece cambios, de a uno, y con cada uno tiene que fallar alguna. Los cambios usan la tabla `sesiones` y la huella SHA-256 como vienen: no las cambies.

Un «Todo bien» no comprueba tus predicciones ni tus explicaciones, ni qué hace un navegador con la cookie.

Qué trae esta copia y qué no: las contraseñas se guardan con un hash lento, los intentos fallidos esperan, cada cliente ve solo sus reparaciones y hay cabeceras de seguridad. No trae archivos subidos ni recuperación de la cuenta. Las contraseñas de `apoyo.py` llevan un hash rápido, solo para que las pruebas no tarden.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
