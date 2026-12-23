# Probar el programa sin llamar al modelo

El laboratorio de la clase 11 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y los guiones son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `pruebas` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Escribí tus pruebas en `test_agente.py`.
3. `python3 -m unittest`, desde tu carpeta, las corre todas. Con `-v` muestra sus nombres. Cada prueba arma `mesa.db` de cero.
4. `sh check.sh CARPETA` prueba tus pruebas. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué se espera de `test_agente.py`:

- Con el programa completo pasan todas, en cualquier orden y aunque cambien las palabras de los mensajes.
- Al sacar cada protección falla al menos una, y hay una prueba distinta para cada una de las cinco.
- Falla al menos una si la protección contesta que frenó y el pedido se hace igual, si el programa rechaza todo y si un sí para un aviso sirve para cualquier otro.
- Siempre terminan: un guion sin fin se cuenta como falla después de diez segundos.

No importan los nombres de las pruebas, cuántas sean ni cómo estén escritas. Cada renglón del verificador empieza con `bien` o con `FALLA`. Si dice que una prueba «se cortó con un error», la prueba lo notó, pero el programa se rompió antes de que comparara. Si dice que al guion le falta la respuesta final, eso no cuenta: agregá `responde("...")` y volvé a correrlo. No revisa tus predicciones ni tus explicaciones. Usa su propia copia de los demás archivos y no cambia los tuyos.

El sí de una persona está simplificado: acá no vence ni se gasta, y no se guarda en la base.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `Ran 0 tests` o `No module named` | La terminal está en otra carpeta. Entrá en `pruebas` con `cd` |
| `falta escribir` | Falta borrar la línea `self.fail(...)` de esa prueba |
| `el guion se terminó y le falta una respuesta final` | Agregá `responde("...")` al final del guion |
| `IndentationError` en `agente.py` | Le pusiste `#` a una sola de las dos líneas. Van las dos, el `if` y el `return` |
| La prueba no termina | Cortala con `Ctrl` y `C`. El guion no tiene fin |
| Una prueba falla con el programa completo | Mirá si `agente.py` quedó con algún `#` de más. Para volver al principio, copialo de nuevo desde `inicial/` |

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte pruebas correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
