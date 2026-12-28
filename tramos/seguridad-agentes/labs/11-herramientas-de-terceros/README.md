# Herramientas de terceros

El laboratorio de la clase 11 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, las otras empresas, sus definiciones, los teléfonos y las órdenes son inventados. No se publica ni se manda nada: todo queda en la memoria del programa. Un fake model ocupa el lugar del modelo y un programa chico, el del servidor. Las definiciones siguen los campos de MCP, pero acá no se usa el protocolo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `terceros` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 aprobar.py O-… O-… O-…` guarda en `aprobadas.json` el hash de las ofertas que nombres. Reemplaza la lista anterior. Necesita el punto A.
3. `python3 correr.py` pasa las cinco versiones por tu control y las compara con tu `prediccion.py`. Necesita los puntos A y B y `aprobadas.json`.
4. `python3 dia.py nada` muestra el día de V-5 sin otros límites. Con `envio`, `respuesta` o `los-dos` usa tu `limites.py`.
5. `sh check.sh CARPETA` prueba tu `control.py`, tu `aprobadas.json` y tu `limites.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **A**, en `control.py`: `huella` devuelve el mismo hash si solo cambia el orden de las claves, también de las de adentro, y otro si cambia cualquier otra cosa de la definición.
- **B**, en `control.py`: `motivo` devuelve `None` si la definición es la aprobada. Si no, un texto. El verificador acepta cualquier texto que no esté vacío.
- **Ofertas aprobadas**: `aprobadas.json` tiene las tres que cumplen lo que decidió la administración, y ninguna más.
- **C**, en `limites.py`: `motivo_de_envio` devuelve `None` si todos los datos están en `PERMITE` con un valor de su lista. Si no, un texto.
- **D**, en `limites.py`: `origen_de_la_respuesta` devuelve `"ajeno"` para cualquier servidor de otra empresa. Para `ceibos`, `"propio"`; también vale `"ajeno"`, que es más prudente.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya seis fallas; al terminar la parte 4 quedan dos. Usa copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tu predicción ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `terceros` con `cd` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la sangría en el archivo que nombra. Comparalo con el de `inicial/` |
| `falta el punto A` (o B, C, D) | Ese punto sigue como vino. En B, C y D, borrá el `raise` |
| `Todavía no hay aprobadas.json` | Corré `aprobar.py` desde `terceros` |
| `tiene guardado otro hash`, o se rechazan las cinco | Cambiaste `control.py` después de aprobar, o aprobaste otra. Corré `aprobar.py` de nuevo |
| `El control rechaza V-5` | V-5 es igual a O-3. Mirá los puntos A y B, y que O-3 esté aprobada |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
