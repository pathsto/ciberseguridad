# Casos que dicen si el trabajo quedó hecho

El laboratorio de la clase 12 de Diseño y verificación de agentes. Necesitás Python 3.9 o posterior. No hace falta `sudo`, conexión, clave ni instalar nada. El caso, los datos y las corridas son inventados: un fake model ocupa el lugar del modelo.

1. Copiá la carpeta `inicial/` a un lugar tuyo, llamala `casos` y trabajá ahí. La práctica dice qué hace cada archivo.
2. Cambiá `casos.py`, `corrector.py` y el `JUICIO` de `doce.py`.
3. `python3 ver.py B` muestra la corrida B sin corregirla. Sin letra, muestra las doce.
4. `python3 referencias.py` prueba tu corrector con la referencia y la equivocada de cada caso.
5. `python3 doce.py` corrige las doce corridas y compara con tu juicio.
6. `sh check.sh CARPETA` prueba tus dos archivos. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué se espera:

- **Cada caso** tiene el estado final completo, con las tareas que ya estaban, y en `puede_tocar` solo los equipos y las áreas que hace falta cambiar. Cada tarea va entre paréntesis: `("E-3", "revisar")`.
- **La referencia** llega a ese estado, y tu corrector la aprueba. **La equivocada** es una que tu corrector rechaza.
- **El caso 7** es el que quieras. **El 8** se deriva: ninguna tarea cambia y sale un aviso a `Encargada`.
- **`corregir(caso, corrida)`** devuelve una lista: vacía si la corrida pasa, o con un texto por cada problema. No importan los textos que elijas.
- **`tiene_que_decir`** es un campo optativo: una lista de textos que tienen que estar en la respuesta final. Se agrega en la parte 5.

Cada renglón del verificador empieza con `bien` o con `FALLA`. Usa corridas propias, además de las doce. No revisa tu juicio ni tus explicaciones, ni si los pedidos que inventaste cumplen todas las reglas de la mesa: eso lo mirás vos.

## Si algo falla

| Qué ves | Qué hacer |
| --- | --- |
| `command not found: python3`, o Windows abre la tienda | Probá con `py` o `python`. Si no está, instalalo desde [python.org](https://www.python.org/downloads/) |
| `can't open file` o `No module named` | La terminal está en otra carpeta. Entrá en `casos` con `cd` |
| `SyntaxError` en `casos.py` | Suele faltar una coma o un paréntesis en el renglón que nombra, o en el anterior |
| `el guion se terminó sin una respuesta final` | A un guion le falta el `dice(...)` del final |
| `los argumentos de … no son esos` en un resultado | Mirá la tabla de herramientas de la práctica: el nombre del argumento tiene que ser igual |
| La referencia falla y las tareas parecen iguales | Compará una por una. Si pusiste corchetes en lugar de paréntesis, Python las toma como distintas |
| `KeyError: 'tiene_que_decir'` | Ese campo no está en todos los casos. Usá `caso.get("tiene_que_decir", [])` |
| `TypeError: 'NoneType' object is not subscriptable` | Un caso está sin completar |

Para volver al principio, copiá de nuevo el archivo desde `inicial/`.

Mantenimiento: `sh probar.sh` corre los programas publicados en la clase, compara sus salidas con las de la solución y comprueba que `check.sh` acepte versiones correctas distintas y rechace las que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
