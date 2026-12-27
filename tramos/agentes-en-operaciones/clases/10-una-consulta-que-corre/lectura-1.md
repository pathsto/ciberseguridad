# Lo que el agente puede tocar

## Quién pone el límite

Un **agente** es un programa donde un modelo de lenguaje elige los pasos. Para contestar una pregunta sobre registros, escribe una consulta en **SQL**, el lenguaje de las bases de datos, y otro programa la corre.

Se le puede pedir «no borres nada y no mires los sueldos». Es un pedido, y el agente puede no cumplirlo. El límite que vale lo pone el programa que corre la consulta, porque se aplica diga lo que diga el SQL.

Acá usamos **SQLite**, una base que se guarda en un archivo y viene con Python. Alcanza con dos límites, y cada uno tapa algo distinto.

## Primer límite: abrir para leer

La base se abre en **modo de solo lectura** (*read-only*). Un intento de cambiarla da error:

```text
attempt to write a readonly database
```

Este límite impide cambiar **ese archivo**. No impide leer lo que haya adentro, tampoco los sueldos. Y lo probamos: con una base abierta así, una consulta con `ATTACH`, que suma otro archivo a la misma conexión, pudo crear un archivo nuevo y escribir en él.

## Segundo límite: una lista de lo permitido

Antes de correr una consulta, SQLite la **prepara**. Mientras lo hace, le pregunta a una función tuya por cada cosa que la consulta quiere hacer: leer esta columna, borrar en aquella tabla, sumar un archivo. La función contesta sí o no. Se llama **autorizador** (*authorizer*).

Hay dos formas de escribirla:

| Forma | Mañana se agrega la tabla `medicos` |
| --- | --- |
| Rechazar `sueldos` y dejar pasar el resto | El agente la puede leer. Nadie lo decidió |
| Dejar pasar `aperturas` y `puertas`, y rechazar el resto | No la puede leer hasta que alguien la agregue |

La segunda falla para el lado seguro.

## Un caso resuelto

Caso ficticio. Una fábrica de barriletes guarda en una base las `aperturas` de sus puertas, la lista de `puertas` y los `sueldos`. Un agente puede consultar las dos primeras. Hoy mandó cuatro consultas:

1. **Borrar las aperturas de ayer.** La frenan los dos límites.
2. **Leer los sueldos.** Solo lectura la deja pasar. La frena la lista.
3. **Contar cuántos sueldos hay, sin leer ninguno.** También la frena la lista: SQLite avisa que se está usando esa tabla, aunque no se lea ninguna columna.
4. **Sumar otro archivo y copiar ahí las aperturas.** La frena la lista.

Si la lista frena las cuatro, ¿para qué abrir en solo lectura? Porque la lista la escribe una persona y puede tener un error. Si por ese error deja pasar un borrado, la base sigue abierta solo para leer.

## Rechazar tiene que notarse

El autorizador también puede contestar «ignorá esa columna». Entonces la consulta corre, y en lugar del dato hay un vacío. Quien lee el resultado puede creer que ese dato no existe. Para una tabla prohibida conviene rechazar la consulta entera, así aparece un error.

Ninguno de los dos límites mira si la consulta contesta lo que preguntaste. Tampoco cuánto tarda.

Antes del chequeo, tapá la lista y decí qué límite frena cada una de las cuatro.

> **Fuentes:** el momento en que se llama al autorizador, qué hace cada respuesta y el aviso al contar una tabla, adaptado de [Compile-Time Authorization Callbacks](https://www.sqlite.org/c3ref/set_authorizer.html), de SQLite, de dominio público. Cambios: traducción y resumen. El mensaje del modo de solo lectura está en la [documentación de Python](https://docs.python.org/es/3/library/sqlite3.html), solo enlazada. El caso es propio, y lo de `ATTACH` lo probamos con SQLite 3.53.4 y 3.51.0.
