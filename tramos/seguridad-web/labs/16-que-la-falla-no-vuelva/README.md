# Que la falla no vuelva

El laboratorio de la clase 16 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, con una causa repetida en varias rutas. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller16`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. `python3 -m unittest discover -s pruebas` corre todas las pruebas.
4. `python3 buscador.py` lee el código y marca lugares para mirar. No necesita Flask.
5. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación, tu buscador y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.
6. Desde tu carpeta, `python3 fallas.py poner CARPETA_NUEVA` arma el ensayo de la parte 5, y `python3 fallas.py comparar CARPETA` muestra las respuestas. En las dos órdenes, escribí adelante de `fallas.py` la ruta de este laboratorio.

`banco.py`, `registro_nuevo.py` y `probar.py` tienen las respuestas: no los abras antes de terminar.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. Esta copia tiene fallas a propósito: no se publica en internet.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** cada cuenta llega a lo suyo y recibe 404 en lo ajeno, sin que nada cambie en la base. Exportar puede rechazar el pedido o mostrar solo lo propio.
- **El buscador:** le da una muestra con seis funciones y mira cuáles nombra.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después la rompe de doce maneras, de a una, y con cada una tiene que fallar alguna. Son once si todavía no sumaste la factura.

Un «Todo bien» no comprueba tu tabla, tus notas ni tu dictamen, y no dice que no haya otras fallas.

`fallas.py` elige cinco fallas de diez para la clase. Con `--evaluacion` elige cinco de otras ocho y arma un registro con afirmaciones para decidir. Lleva tus pruebas y tu buscador a la carpeta nueva, no tu aplicación. El archivo `.fallas` guarda cuáles tocaron, codificadas para no leerlas sin querer; no es un secreto.

Qué trae esta copia: claves, sesiones, recuperación de la cuenta, permisos por rol, fotos, cabeceras de seguridad, comprobación del origen, un agente simulado, precios de un proveedor simulado y un registro. Los correos y los proveedores no salen de tu máquina. La cookie va sin `Secure` solo en las pruebas, porque ahí no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` y `fallas.py` acepten versiones correctas y rechacen las que no cumplen.
