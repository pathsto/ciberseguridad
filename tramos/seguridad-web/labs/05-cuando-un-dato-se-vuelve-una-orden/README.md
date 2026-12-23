# Cuando un dato se vuelve una orden

El laboratorio de la clase 5 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, con cinco funciones que juntan un dato con una orden. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller05`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las fallas están en `taller/consultas.py` y en `taller/etiquetas.py`.
4. `python3 explorar.py` muestra la orden que arma cada función. No necesita Flask.
5. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Esta copia tiene fallas a propósito: no se publica en internet. Los textos de prueba cambian cuántas filas vuelven o crean un archivo vacío en una carpeta temporal.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** le manda datos comunes, que tienen que seguir andando, y datos que no tienen que cambiar la orden. Un orden desconocido se puede rechazar, con 400 o 422, o reemplazar por uno propio. El programa de etiquetas se llama sin shell.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace nueve cambios, de a uno, y con cada uno tiene que fallar alguna. En Windows son ocho: el de `shell=True` se saltea.

Un «Todo bien» no comprueba tu tabla ni tus explicaciones, y no dice que no haya otras fallas.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol, validación al cargar una reparación y cabeceras de seguridad. Suma una tabla, `filtros`. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses de guía para el ejercicio.
