# Un buscador que lee el código

## Buscar texto y buscar forma

Ya tenés la causa en una frase. ¿Cómo se encuentra en todo el programa?

Buscar un texto, por ejemplo con `grep`, es rápido y a veces alcanza. Pero un texto no sabe qué es: el nombre de una función aparece igual en una llamada, en un comentario y en un mensaje.

Python puede leer un programa **sin ejecutarlo** y convertirlo en un árbol. El módulo se llama `ast`, por *abstract syntax tree*, árbol de sintaxis abstracta. Cada parte del código es un nodo:

| En el código | En el árbol |
| --- | --- |
| `def ver(numero):` | `FunctionDef`, con `name`, `args`, `decorator_list` y `lineno`, el número de línea |
| `abort(404)` | `Call`. Su `func` es un `Name`, con el nombre en `id` |
| `con.execute(...)` | `Call`. Su `func` es un `Attribute`, con el nombre en `attr` |
| `"SELECT 1"` | `Constant` |

Los comentarios no están en el árbol.

## Un ejemplo resuelto

Causa: «un dato pegado en una consulta». Forma: una llamada a `execute` cuyo primer valor no es un texto fijo.

```python
import ast
from pathlib import Path

for archivo in sorted(Path("taller").rglob("*.py")):
    for nodo in ast.walk(ast.parse(archivo.read_text(encoding="utf-8"))):
        if (isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Attribute)
                and nodo.func.attr == "execute" and not isinstance(nodo.args[0], ast.Constant)):
            print(f"{archivo.name}:{nodo.lineno}")
```

1. `rglob` recorre los archivos de la carpeta.
2. `ast.parse` arma el árbol de cada uno, y `ast.walk` pasa por todos sus nodos.
3. `isinstance` pregunta de qué clase es cada nodo. Interesan las llamadas a algo que termina en `.execute`.
4. Si el primer valor es una constante, no hay nada pegado. Si no lo es, muestra dónde.

Sobre el taller de reparaciones de la práctica dice esto:

```text
listados.py:33
reparaciones.py:111
reparaciones.py:26
```

Son tres lugares **para mirar**, no tres fallas. En el primero se pega el orden de la lista, que antes se comprobó contra una lista fija. En el segundo, el nombre de una columna, que sale de otra lista fija. En el tercero, la consulta se elige de un diccionario escrito en el programa. Las tres son **falsas alarmas**: tienen la forma y no tienen la causa.

El buscador no lo puede saber. Señala, y una persona decide.

## Qué hacer con una falsa alarma

Si la borrás de la salida y seguís, la próxima persona la vuelve a investigar. Si cambiás la regla para que no moleste, puede dejar de ver una falla. Lo más útil es una lista corta de lugares **aceptados**, cada uno con su motivo. Así, el buscador sigue avisando de todo lo demás, y el motivo se puede discutir.

## Lo que no puede ver

También hay fallas que no tienen la forma. Este buscador no se entera si:

- el dato se pega en un archivo que no es de Python, como una plantilla;
- la consulta se ejecuta con otro nombre, como `executemany`;
- el dato no se pega en una consulta sino en la orden para otro programa.

Un buscador que no marca nada dice una sola cosa: en lo que leyó, nada tiene **esa** forma. Antes de creerle, probalo con un ejemplo malo escrito por vos. Uno que no marca nunca también termina sin avisos.

## Completá la razón

En la práctica buscás otra causa: «una ruta recibe el número de una reparación y no pregunta de quién es». Un pedazo de ese buscador mira si una función recibe un parámetro con cierto nombre:

```python
def recibe(funcion, nombre):
    return nombre in [____ for parametro in funcion.args.args]
```

`funcion.args.args` es la lista de parámetros, y cada uno guarda su nombre en `arg`. Pensá qué va en el hueco, y qué pasaría con una ruta que recibe ese número de otra manera, por ejemplo después del `?` de la dirección.

> **Fuente:** qué guarda cada nodo y qué hacen `parse` y `walk`, de [ast: Abstract Syntax Trees](https://docs.python.org/3/library/ast.html), documentación de Python; solo se enlaza. El buscador, sus límites y los ejemplos son propios. La salida es de estos mismos programas, en el CI del repositorio.
