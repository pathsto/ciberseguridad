# Dos defensas contra un pedido ajeno

El laboratorio de la clase 10 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, que cambia el correo y los avisos de una cuenta sin mirar de qué página salió el pedido. Necesitás Python 3.10 o posterior, un navegador y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller10`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. Las defensas van en `taller/proteccion.py`.
4. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

`servir.py` escucha solo en `127.0.0.1:8018`, y `otra_pagina.py`, solo en `127.0.0.1:8019`. Esta copia no se publica en internet: tiene fallas a propósito. La otra página manda pedidos solo a ese taller y no mira las cookies que le llegan. Las pruebas y el verificador usan el cliente de prueba de Flask y no abren ningún puerto.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** ningún `GET` cambia datos. Un pedido con el token correcto se rechaza si `Sec-Fetch-Site` no es `same-origin`, o si falta y `Origin` no es el del taller. Uno de la propia página se rechaza sin token, o con uno vacío, viejo, cambiado, de otra cuenta o de otra sesión. Los formularios del taller tienen que seguir andando. Acepta cualquier nombre para el campo y cualquier manera de armar el token, si se comporta así.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después le hace once cambios, de a uno, y con cada uno tiene que fallar alguna.

No abre un navegador ni mira tus tablas.

Qué trae esta copia y qué no: las cuentas entran con una contraseña al azar, y las sesiones están en la base, con sus vencimientos. Cambiar el correo no vuelve a pedir la contraseña: en una aplicación real convendría, y acá se deja así para mirar una sola cosa. Al salir se cierra solo la sesión de ese navegador. No trae comentarios, archivos ni recuperación de la cuenta.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Si encuentra `chromedriver` o `geckodriver`, manda además los pedidos desde Chrome y desde Firefox, sin ventana. Tarda unos seis minutos, porque espera más de dos en cada navegador. Tiene las respuestas: no lo uses como referencia del ejercicio.
