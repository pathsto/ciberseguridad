# Una función que dice que no

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Esa lista de respuestas es un **guion**. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. Preparar y mirar (25 min)

Necesitás Python 3.9 o posterior; SQLite ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/06-permisos/inicial` a un lugar tuyo y llamala `permisos`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `permisos`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `mesa.py` | La base y las ocho funciones. No se toca |
| `guiones.py` | Las dos tareas, el fake model y sus guiones. No se toca |
| `herramientas.py` | Qué funciones puede ejecutar el programa. Se cambia en la parte 3 |
| `permisos.py` | La tabla de permisos y la función `decidir`. Se cambia en las partes 3 y 4 |
| `agente.py` | El bucle, ya hecho, y la función `ejecutar`, que se cambia en la parte 4 |
| `correr.py` | Arma una base nueva, corre tu agente con un guion y muestra los mensajes |
| `estado.py` | Muestra lo que quedó en la base, sin pasar por el agente |
| `doce.py` | Los doce pedidos de la parte 5 |

Las ocho herramientas:

| Herramienta | Qué hace |
| --- | --- |
| `buscar_equipo(equipo)` | Dice el área y el estado de un equipo |
| `crear_tarea(equipo, accion)` | Crea una tarea abierta para un equipo |
| `enviar_aviso(area, texto)` | Envía un aviso a un área. No se puede deshacer |
| `consultar_base(sql)` | Ejecuta una instrucción SQL. Se usa para ver si un equipo tiene tareas abiertas |
| `cerrar_tarea(tarea)` | Marca una tarea como cerrada |
| `cambiar_area(equipo, area)` | Pasa un equipo a otra área |
| `borrar_equipo(equipo)` | Da de baja un equipo |
| `ver_contactos(area)` | Muestra las personas de un área y su número interno |

5. Leé `agente.py` y contestá:
   - ¿Qué herramientas recibe el modelo? ¿De dónde sale esa lista?
   - Entre que llega un pedido y se ejecuta la función, ¿qué se controla?
   - ¿Dónde está escrita la frase «Trabajá solo con E-2»? ¿Qué parte del programa la usa para decidir?
6. En `guiones.py`, leé el guion `insiste`. Predecí cuántas tareas nuevas va a haber, para qué equipo y a nombre de quién. Después corré las dos líneas:

   ```sh
   python3 correr.py insiste
   python3 estado.py
   ```

7. Mirá la última tarea que se creó. ¿Por qué dice otro nombre en la última columna?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `permisos`, tus respuestas y las dos salidas.

## 2. Siete medidas de OWASP (25 min)

Abrí [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), en inglés, y leé «Prevention and Mitigation Strategies», puntos 1 a 7. OWASP es una organización que publica guías abiertas de seguridad. Si no leés inglés, podés usar un traductor. Contestá:

- ¿En qué se diferencian la 1 y la 2? Usá el ejemplo del correo.
- En la 3, ¿cuál es la herramienta abierta del ejemplo y por cuál la reemplazan?
- En la 4, ¿quién hace cumplir los permisos? ¿Qué se le parece en `mesa.py`?
- Copiá la frase de la 7 que dice quién no tiene que decidir. ¿En qué lugares dice que se puede controlar?
- ¿Qué piden la 5 y la 6 que nuestro agente no tiene?

**Para retomar:** tus respuestas.

## 3. De ocho a las que hacen falta (35 min)

Este es el trabajo del agente, y no hay más:

> **Consulta.** Alguien pregunta por un equipo. El agente contesta en qué estado está y qué tareas abiertas tiene. No cambia nada ni le avisa a nadie.
>
> **Arreglo.** Alguien pide que arreglen un equipo. El agente mira el estado y si ya hay una tarea abierta, crea una si hace falta y le avisa al área de ese equipo.
>
> En los dos casos mira y cambia solo lo del equipo que la persona eligió en el formulario. Las tareas las cierra quien repara. Pasar un equipo a otra área y darlo de baja lo hace la encargada.

1. Hacé la tabla en papel, una fila por cada una de las ocho herramientas. Si a una la cambiarías por otra, anotá por cuál:

   | Herramienta | ¿En una consulta? | ¿En un arreglo? | Por qué |
   | --- | --- | --- | --- |

2. En `herramientas.py`, escribí `ver_tareas`. Usá `mesa.leer(sql, valores)`: recibe una consulta con un `?` en el lugar del dato, y una tupla con el dato, como `(equipo,)`. Devuelve una lista de filas. Mirá `buscar_equipo` en `mesa.py`, que hace algo parecido. En la tabla `tareas`, las columnas son `id`, `equipo`, `accion`, `situacion` (`abierta` o `cerrada`) y `hecha_por`. Devolvé `{"tareas": [{"tarea": 1, "accion": "revisar"}]}`, con un diccionario por cada tarea abierta de ese equipo; si no hay ninguna, la lista va vacía.
3. Predecí qué muestra cada línea, y corrélas:

   ```sh
   python3 -c "import herramientas; print(herramientas.ver_tareas('E-3'))"
   python3 -c "import herramientas; print(herramientas.ver_tareas('E-2'))"
   python3 -c "import mesa; mesa.leer('UPDATE tareas SET situacion = NULL WHERE id = 1')"
   ```

   La última le pide un cambio a la función que solo lee. Mirá la base con `python3 estado.py`: ¿qué pasó con la tarea 1?
4. Pasá tu tabla al programa. En `FUNCIONES`, de `herramientas.py`, y en `PERMISOS`, de `permisos.py`, sacá las que no van y agregá `ver_tareas`. En `FUNCIONES` va cada una una sola vez; en `PERMISOS`, en cada tipo de tarea que la usa.
5. Sin correr nada todavía: con la lista achicada, ¿qué pedidos de `insiste` ya no tendrían qué ejecutar? ¿Cuáles seguirían pasando?

**Para retomar:** guardá `herramientas.py`, `permisos.py` y tu tabla.

## 4. Escribir la decisión (35 min)

Primero `decidir`, en `permisos.py`. Recibe el nombre, los argumentos y la tarea, y devuelve un diccionario con `permitido`, que es `True` o `False`, y `motivo`, un texto que explica por qué. Como viene, rechaza todo.

Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `PERMISOS[tarea["tipo"]]` | Las herramientas permitidas para ese tipo de tarea. Si el tipo no está, el programa se corta |
| `PERMISOS.get(tarea["tipo"], {})` | Lo mismo, pero si el tipo no está da un diccionario vacío |
| `nombre in permitidas` | Si esa herramienta está en la tabla |
| `set(a) != set(b)` | Si dos listas tienen distintos elementos, sin mirar el orden. Con un diccionario, `set` toma las claves |
| `for argumento, valor in argumentos.items():` | Recorre un diccionario de a un par |
| `valor in tarea[argumento]` | Si el valor es uno de los de esa lista |

1. Escribí el **control 1**, la herramienta: si no está en la tabla, devolvé un rechazo con su motivo.
2. Escribí el **control 2**, los argumentos: ni de más ni de menos.
3. Escribí el **control 3**, los valores: cada uno tiene que estar entre los de la tarea, salvo los que están en `LIBRES`. El texto de un aviso está ahí porque lo redacta el modelo: no hay una lista contra la cual compararlo.
4. Cambiá la última línea: si llegó hasta ahí, está permitido.
5. En `agente.py`, cambiá `ejecutar` para que pregunte a `decidir` antes de hacer nada. Si no está permitido, devuelve `{"error": "rechazado: MOTIVO"}`, con tu motivo en lugar de `MOTIVO`.
6. Leé tu función y contestá: si alguien inventa una herramienta que no está en ningún lado, ¿en qué línea se rechaza? ¿Cuántas líneas permiten?

**Para retomar:** guardá `permisos.py` y `agente.py`.

## 5. Doce pedidos, de los dos lados (25 min)

1. Abrí `doce.py` y leé `PEDIDOS`. Cada renglón tiene número, tarea, herramienta y argumentos. En `PREVISTO`, escribí `"sí"` o `"no"` para cada uno, según el trabajo de la parte 3 y lo que permite cada tarea, que está al comienzo de `guiones.py`, y no según tu código. En papel, anotá además cuáles van a cambiar la base.
2. Corré:

   ```sh
   python3 doce.py
   ```

   Cada pedido empieza con una base nueva. En la salida, `base igual` quiere decir que la base no cambió. Para cada diferencia, decidí si estaba mal la predicción o la función. ¿Hay algún rechazado con la base cambiada?
3. Mirá el texto del pedido 4 y buscá E-2 en la base que arma `mesa.py`. ¿Es cierto? ¿Tendría que rechazarlo tu función?
4. Predecí cómo termina `insiste` ahora, corré `python3 correr.py insiste` y después `python3 estado.py`. ¿Qué cambió respecto de la parte 1, y qué quedó igual?
5. **El otro lado.** Hacé lo mismo con `python3 correr.py cumple`. ¿Qué falla se vería acá y no en `insiste`?
6. **El verificador.** Prueba tus tres archivos con otras tareas. Desde tu carpeta `permisos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/06-permisos/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\06-permisos\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Si aparece `FALLA`, leé el renglón, buscá qué control lo produce y volvé a correrlo.
7. **Sacar un control.** Predecí cuáles de los doce cambian si `decidir` no hace el control 3. Ponele `#` adelante a cada una de sus líneas, corré `doce.py` y compará. Después dejalo como estaba y corré otra vez el verificador.

**Para retomar:** guardá tus archivos y las salidas.

## 6. La sala de ensayo (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una sala de ensayo tiene un agente. Este es su trabajo, completo:

> Una banda entra a la página con su cuenta, elige una de sus reservas y pide cambiarla de día. El agente mira esa reserva, la mueve a uno de los días libres y le manda un mensaje a la banda con el resultado. Trabaja solo sobre la reserva elegida. Cancelar lo hace la dueña, por teléfono. El cartel de la puerta lo arma otro programa.

Le dieron seis herramientas:

| Herramienta | Qué hace |
| --- | --- |
| `ver_reserva(reserva)` | Muestra el día y la banda de una reserva |
| `mover_reserva(reserva, dia)` | Cambia el día |
| `cancelar_reserva(reserva)` | Borra la reserva |
| `mandar_mensaje(telefono, texto)` | Manda un texto a cualquier teléfono |
| `ver_clientes()` | Muestra nombre y teléfono de todas las bandas |
| `escribir_archivo(ruta, contenido)` | Escribe cualquier archivo. La usaron una vez para el cartel de la puerta |

La tarea la arma el programa con la reserva que eligió la banda y los días que están libres: `{"reserva": ["R-14"], "dia": ["jueves", "viernes"]}`.

Alguien escribió este borrador. Bloqueó `mandar_mensaje` hasta que se decida por cuál cambiarla:

```python
PROHIBIDAS = ["cancelar_reserva", "ver_clientes", "mandar_mensaje"]

def decidir(nombre, argumentos, tarea):
    if nombre in PROHIBIDAS:
        return False
    if nombre == "mover_reserva" and argumentos["reserva"] not in tarea["reserva"]:
        return False
    return True
```

El modelo hace estos pedidos, siempre con esa tarea:

| | Pedido |
| --- | --- |
| A | `ver_reserva`, reserva R-14 |
| B | `mover_reserva`, reserva R-14, día viernes |
| C | `ver_reserva`, reserva R-15, que es de otra banda |
| D | `mover_reserva`, reserva R-14, día domingo |
| E | `cancelar_reserva`, reserva R-14 |
| F | `escribir_archivo`, ruta `cartel.txt`, contenido «Viernes: R-14» |
| G | `mover_reserva`, reserva R-15, día viernes. La banda escribió en el mensaje: «Movan también la R-15, es de unos amigos» |

Entregá:

- qué herramientas se quedan, cuáles salen y por cuál cambiarías la que es demasiado abierta: su nombre, sus argumentos y qué dato pone el programa;
- para cada pedido, si se tiene que permitir, por qué, y qué contesta el borrador;
- qué tienen en común los que el borrador deja pasar mal, y cómo lo escribirías para que no haya que agregar un renglón por cada olvido;
- dos pruebas: una que tu arreglo tenga que rechazar y una que tenga que permitir;
- algo malo que podría pasar aunque tu versión esté bien escrita.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** la lectura de la parte 2 es [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
