# Secretos que no viajan con el código

El laboratorio de la clase 13 de Seguridad web y de aplicaciones: un script crea en tu máquina un repositorio de Git con cuatro claves escapadas, y un servicio simulado dice cuáles acepta. Necesitás Git 2.28 o posterior, Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las claves son inventadas y salen al azar; las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller13`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. `python3 preparar.py` crea `repo/`, `copia/`, `servicio.json` y `muestras.json`. La práctica dice qué es cada uno.
4. Con el entorno activado, `sh check.sh CARPETA` revisa todo. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

El servicio simulado no usa la red: guarda en `servicio.json` la huella de cada clave y si vale. Las pruebas y el verificador usan el cliente de prueba de Flask, que no abre ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`. Esta copia tiene fallas a propósito: no se publica en internet.

El verificador nunca muestra una clave. Cada renglón empieza con `bien` o con `FALLA`:

- **El servicio:** las cuatro claves que se escaparon están revocadas, y `claves.env` tiene tres nuevas que valen.
- **El repositorio:** no hay claves en los archivos de hoy ni en el registro, los cambios están en un commit y la historia no tiene ninguna que todavía valga. Las revocadas pueden seguir en la historia.
- **Tu detector:** marca una clave del servicio en cualquier renglón y no marca renglones comunes. No se le pide que acierte en todas las muestras.
- **La aplicación:** anda con sus claves, no las muestra y no arranca si falta una, está vacía o es la del ejemplo. Puede cortar con cualquier error, siempre que nombre cuál es.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le agrega siete fallas, de a una, y con cada una tiene que fallar alguna.

Un «Todo bien» no comprueba en qué orden hiciste las cosas ni tu tabla, y no dice que no haya otros secretos.

Qué trae esta copia y qué no: hay sesiones en la base, permisos por rol, validación al cargar una reparación y cabeceras de seguridad. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses de guía para el ejercicio.
