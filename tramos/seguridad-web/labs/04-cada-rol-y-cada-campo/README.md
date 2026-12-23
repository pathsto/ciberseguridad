# Qué puede hacer cada rol, y en qué campos

El laboratorio de la clase 4 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, con tres roles. La copia esconde un botón y no protege su ruta, y guarda cualquier campo que llegue. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller04`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo y en qué orden abrirlos. Empezá por `matriz.py`, sin mirar `taller.py`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación, tu matriz y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

Todo usa el cliente de prueba de Flask: nada abre un puerto. No publiques esta aplicación ni la pongas en una red.

El verificador trabaja en una copia temporal, con el `apoyo.py` original. Cada renglón empieza con `bien` o con `REVISAR`:

- **Tu `taller.py`:** hace un pedido por cada celda, con cuentas y reparaciones nuevas. Comprueba también que la decisión se tome antes de llegar a la función, que una ruta agregada sin regla quede cerrada, que una columna nueva quede cerrada, que un rol retirado deje de valer con la sesión abierta y que el permiso sobre el dato siga. Un rechazo puede ser cualquier código de 400 a 499. Un campo que no está permitido se puede rechazar o ignorar.
- **Tu `matriz.py` y tu `pruebas.py`:** tienen que pasar con tu aplicación. Después da vuelta la respuesta de cada celda, de a una, y alguna de tus pruebas tiene que avisar. Puede tardar medio minuto.

Un «Todo coincide» no revisa tus predicciones ni tus explicaciones.

Qué no tiene esta copia: página de ingreso, protección contra pedidos armados desde otro sitio (CSRF) ni registro de los rechazos. Las pruebas abren la sesión escribiéndola directamente.

Mantenimiento: `bash probar.sh` instala Flask en un entorno temporal, resuelve la práctica, compara las salidas publicadas en la clase y comprueba que el verificador acepte otras respuestas correctas y rechace las que no cumplen. Tiene las respuestas: no lo uses de guía.
