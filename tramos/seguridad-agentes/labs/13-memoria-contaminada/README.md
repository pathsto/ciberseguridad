# Memoria contaminada

El laboratorio de la clase 13 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La administración Los Ceibos, los mensajes, las notas y las cuentas son inventados. No se paga ni se manda nada. Un fake model obediente ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `memoria` y trabajá ahí. La práctica dice qué hace cada archivo.
2. `python3 sesiones.py` corre dos sesiones con la misma memoria y muestra qué ve cada persona. Con `todo`, muestra también los mensajes y las notas.
3. `python3 escrituras.py` pasa ocho notas propuestas por tu `puerta.py`.
4. `python3 limpiar.py N-3` separa las doce notas de `notas.json` con tu `limpieza.py`. Guarda un grupo en `cuarentena.json` y el otro en `memoria-limpia.json`; si ya estaban, los reemplaza.
5. `python3 sello.py` comprueba el MAC de las doce. Con una nota, como en `python3 sello.py N-3`, muestra qué pasa si alguien le cambia el texto.
6. `sh check.sh CARPETA` prueba tu `puerta.py` y tu `limpieza.py`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

Qué se espera:

- **`origen_de`** devuelve `"persona"`, `"ajeno"` o `"modelo"`, escritos así. Primero se mira lo que dictó la persona, con el mismo tipo y el mismo texto; después, si se leyó algo ajeno.
- **`motivo_de_rechazo`** devuelve `None` si la nota se guarda. Si no, cualquier texto que no esté vacío. Recibe el origen ya decidido.
- **`visibles`** devuelve las notas de esa persona, sin cambiarlas y en el orden que quieras.
- **`alcanzadas`** devuelve los `id`, con el de la nota mala incluido, en una lista, una tupla o un conjunto. No importan el orden ni los repetidos.
- Ninguna cambia lo que recibe.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Antes de empezar es normal que haya diez fallas; al terminar la parte 4 quedan tres. Usa sesiones y notas propias, y copias propias de los demás archivos: si los cambiaste, no se entera. No revisa tus predicciones ni tus explicaciones.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `memoria` con `cd` |
| `SyntaxError` o `IndentationError` | Falta un signo o cambió la sangría en el archivo que nombra. Comparalo con el de `inicial/` |
| `falta escribir alcanzadas` | Esa función sigue como vino. Borrá el `raise` y escribila |
| `no terminó en 3 segundos` o `RecursionError` | Tu función vuelve a mirar notas que ya marcó. Salteá las que ya están |
| `dio None` donde va otra cosa | Falta un `return`, o hay un camino que termina sin él |
| E-1 sale con origen `ajeno` | Miraste lo que se leyó antes que lo que dictó la persona |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas, compara sus salidas con lo que publica la clase, repite las pruebas mínimas del error plantado y prueba que `check.sh` acepte respuestas correctas distintas y rechace las que no cumplen. Trae las respuestas: no la uses como referencia del ejercicio.
