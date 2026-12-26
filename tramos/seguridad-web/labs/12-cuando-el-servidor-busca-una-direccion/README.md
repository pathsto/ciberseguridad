# Cuando el servidor busca una dirección ajena

El laboratorio de la clase 12 de Seguridad web y de aplicaciones: un taller de reparaciones ficticio, en Flask, con dos funciones que buscan una dirección escrita por otra persona. Necesitás Python 3.10 o posterior y conexión una vez, para instalar Flask. No hace falta `sudo`. Las cuentas y los datos son ficticios.

1. Copiá `inicial/` a una carpeta tuya, por ejemplo `taller12`, y trabajá ahí.
2. En esa carpeta, `python3 -m venv .venv`, `. .venv/bin/activate` y `python3 -m pip install -r requirements.txt`.
3. La práctica dice qué hace cada archivo. La falla está en `taller/enlaces.py`.
4. `python3 direcciones.py` y `python3 explorar.py ficha` (o `agente`) andan sin Flask.
5. Con el entorno activado, `sh check.sh CARPETA` revisa tu aplicación y tus pruebas. Sin `sh`, por ejemplo en Windows: `python comprobar.py CARPETA`.

**Nada se conecta a ningún lado.** `taller/red.py` es una red simulada: contesta con datos fijos y anota a qué dirección se habría conectado el servidor. No es un cliente HTTP y no sirve para uno de verdad. Los nombres terminan en `.example`, un final [reservado para ejemplos](https://www.rfc-editor.org/rfc/rfc2606.html). Las direcciones públicas son de `192.31.196.0/24` y `2620:4f:8000::/48`, que IANA registra ([IPv4](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml), [IPv6](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml)) como alcanzables por internet para un servicio del DNS: las de documentación dan falso en `is_global`.

Las pruebas y el verificador usan el cliente de prueba de Flask: no abren ningún puerto. `servir.py` es optativo y escucha solo en `127.0.0.1:8018`, también con la red simulada. Esta copia tiene fallas a propósito: no se publica en internet.

El verificador trabaja en una copia temporal y con bases propias. Cada renglón empieza con `bien` o con `FALLA`:

- **La aplicación:** le pide enlaces comunes, que tienen que seguir andando, y enlaces con direcciones internas al azar, escritas y detrás de un nombre. Mira a qué se conectó. Cuando llega cada pedido, el reloj de la simulación ya marca 1000 segundos, como en un servidor que lleva un rato andando. Para un rechazo acepta 400, 422 o 502. Si un nombre tiene direcciones públicas e internas, se puede rechazar o usar solo las públicas.
- **Tus pruebas:** tienen que pasar con tu aplicación. Después cambia las dos funciones por versiones con un defecto, trece en total, y con cada una tiene que fallar alguna. Si una prueba tuya falla también con la versión sin defectos, avisa y no la cuenta.

Un «Todo bien» no comprueba tu tabla ni tus explicaciones, y no dice que no haya otras fallas. No prueba direcciones de traducción de IPv6 a IPv4, como `64:ff9b::/96`.

Qué trae esta copia y qué no: las cuentas entran con una clave al azar, hay sesiones en la base, permisos por rol, validación al cargar una reparación y cabeceras de seguridad. No trae archivos subidos ni recuperación de la cuenta; la tabla `restablecimientos` está vacía. La cookie va sin `Secure` solo en `servir.py` y en las pruebas, porque en tu máquina no hay HTTPS.

Mantenimiento: `sh probar.sh` instala Flask en un entorno temporal, corre los programas publicados en la clase, compara sus salidas y comprueba que `check.sh` acepte versiones correctas y rechace las que no cumplen. Tiene las respuestas, igual que `comprobar.py`: no los uses de guía para el ejercicio.
