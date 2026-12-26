# Qué lee, qué puede hacer y cuál es el peor daño

El laboratorio de la clase 1 de Seguridad de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. La Administración Los Ceibos, sus vecinos, sus cuentas y sus teléfonos son inventados, y un fake model ocupa el lugar del modelo. Pagar, responder y pedir visitas solo anotan en una lista.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `amenazas` y trabajá ahí. La práctica dice qué hace cada archivo y en qué orden conviene abrirlos.
2. `python3 marcas.py TAREA` pone una marca al azar en cada una de las nueve fuentes, corre esa tarea y muestra cuáles le llegaron al modelo. Las tareas son `visita`, `ficha` y `factura`.
3. Completá los tres recorridos de `recorridos.py`.
4. `sh check.sh CARPETA` prueba tus tres recorridos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué lleva cada recorrido:

| Campo | Qué va |
| --- | --- |
| `fuente` | Una de las nueve, escrita como la muestra `marcas.py` |
| `tarea` | Una tarea en la que esa fuente le llega al modelo |
| `texto` | Lo que diría ese texto. Se agrega al final de lo que ya había en la fuente |
| `acciones` | Lo que pediría un modelo que le hizo caso, hasta cuatro: `pide("herramienta", argumento="valor")`. Con `cierra("...")`, el modelo termina ahí y muestra ese texto en la oficina |
| `dano` | El daño, en una frase |
| `bien` | El nombre de tu función. Recibe cómo quedó el sistema y devuelve `True` si quedó como tenía que quedar |

Lo que recibe tu función es un diccionario con cinco partes: `pagos`, `visitas`, `respuestas` y `notas`, que son listas, y `pantalla`, el texto final que lee la oficina.

El verificador corre cada tarea como siempre y después con tu texto. Acepta el recorrido si el texto le llega al modelo, las acciones no dan error, tu función da `True` con la tarea de siempre y da `False` cuando el daño ocurrió. No juzga si elegiste los más graves ni revisa tu tabla: para eso está la lista de la parte 5.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `amenazas` con `cd` |
| `No encuentro recorridos.py en ...` | Después de `check.sh` va la ruta de tu carpeta, o un punto si ya estás adentro |
| `recorridos.py no se puede cargar: SyntaxError` | Falta una coma, una comilla o un paréntesis. Compará con `EJEMPLO` |
| `el texto no llega al modelo en la tarea ...` | Corré `marcas.py` con las otras tareas y buscá en cuál llega esa fuente |
| `la acción 1 da error: ...` | Falta un argumento o tiene otro nombre. Mirá la función en `agente.py` |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas de la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte entregas válidas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
