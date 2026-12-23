# La tarea que apareció dos veces

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave de ningún servicio.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos, las fallas y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. La mesa está en tu computadora y las esperas son simuladas: el programa las escribe y sigue.

## 1. Preparar y mirar (25 min)

Necesitás una terminal y Python 3.9 o posterior; SQLite ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/08-errores-y-reintentos/inicial` a un lugar tuyo y llamala `reintentos`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `reintentos`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión con `python3 --version`. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `mesa.py` | La mesa de ayuda: su base, `crear_tarea` y `buscar_por_clave`. Le cambiás dos cosas en la parte 4 |
| `agente.py` | El programa. El ciclo ya está; trabajás en `clave_del_paso` y `hacer_paso` en la parte 5 |
| `conexion.py` | Lo que hay entre los dos. Hace que falle de distintas maneras. No se toca |
| `guiones.py` | El fake model y lo que contesta en cada caso. No se toca |
| `correr.py` | Corre un caso desde cero |
| `estado.py` | Muestra las tareas guardadas, sin pasar por el agente |
| `misma_clave.py` | Le pide a la mesa dos veces lo mismo, sin agente |

La tercera herramienta de la cooperativa, `enviar_aviso`, no está en este laboratorio.

5. Leé `mesa.py`. ¿Qué dos fallas propias tiene y qué promete cada una sobre lo que se hizo?
6. Leé `hacer_paso` en `agente.py`. ¿Qué errores atrapa `except Exception`? ¿Qué diferencia hace entre ellos?
7. Escribí qué esperás ver y corré:

   ```sh
   python3 correr.py bien
   python3 estado.py
   ```

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `reintentos` y tus respuestas.

## 2. Dos lecturas en inglés (25 min)

Si no leés inglés, podés usar un traductor.

1. Abrí el [§9.2.2 del RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), «Idempotent Methods». Es menos de una página. Un *method* es la acción que lleva un pedido de HTTP, como GET, que lee; PUT, que guarda algo en un lugar; o POST, que se usa, por ejemplo, para crear. Contestá:
   - ¿Qué métodos son idempotentes? ¿Está POST?
   - Un servidor anota cada PUT en un registro, también los repetidos. ¿Deja de ser idempotente? Copiá la parte que lo dice.
   - ¿En qué dos situaciones un cliente sí puede repetir solo un pedido que no es idempotente?
   - ¿Cuál de las dos se parece a la clave por paso y cuál a preguntar por el estado?

   La sección termina recomendando que un cliente no repita solo una repetición que ya falló. Es un consejo general para HTTP. En la parte 5 hacemos hasta tres repeticiones porque la mesa promete reconocer la clave, con esperas y un tope. Es una elección de esta clase.
2. Abrí el [factor 9 de 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), «Compact Errors into Context Window». Contestá:
   - En el primer ejemplo, ¿qué se hace con el error?
   - ¿Qué cuenta `consecutive_errors` y qué se hace al llegar al tope?
   - Ese ejemplo atrapa cualquier error igual. ¿Qué pasaría si `handle_next_step` crea una tarea y hay un timeout?

**Para retomar:** tus respuestas.

## 3. La tabla y el reintento a ciegas (35 min)

1. En papel, antes de correr nada, completá la tabla. Las cuatro primeras columnas salen de la descripción de cada caso.

   | Caso | Qué pasa del lado de la mesa | Qué recibe el programa | ¿Se sabe si se hizo? | Qué harías: esperar y repetir, corregir, preguntar por el estado o derivar | Tareas que va a dejar el programa como está |
   | --- | --- | --- | --- | --- | --- |
   | `bien` | Crea la tarea y contesta | | | | |
   | `ocupada` | Dos veces avisa que no puede; después, sí | | | | |
   | `rechaza` | El modelo pide E-9, que no existe; si recibe el error, pide E-3 | | | | |
   | `muda` | La primera vez crea la tarea y no llega a contestar | | | | |

   En la quinta columna, pensá en la mesa **como está ahora**, sin claves. Suponé que el programa puede leer la lista de tareas y que nadie más la usa. En la cuarta, contestá por el programa, que no ve la segunda columna. Si no hay nada que resolver, escribí «seguir».
2. Corré los cuatro. Después de cada uno, corré `python3 estado.py` y anotá cuántas tareas quedaron.

   ```sh
   python3 correr.py muda
   python3 estado.py
   ```

3. En `rechaza`, ¿cuántos intentos fueron inútiles? ¿Cómo lo sabías desde el primero?
4. Compará `muda` con un quinto caso, `perdida`, donde el pedido se pierde antes de llegar. Escribí en qué se diferencia el primer renglón de las dos salidas. ¿Con qué dato podría el programa haber elegido distinto?
5. Corré `siempre-ocupada` y mirá la base. ¿Qué dice el modelo y qué pasó? Anotá qué tendría que haber recibido la persona.

**Para retomar:** la tabla, con lo previsto y lo que salió. No la corrijas: la vas a comparar.

## 4. La mesa reconoce la clave (25 min)

`crear_tarea` ya recibe una `clave` y la guarda, pero no la mira.

1. Predecí qué deja `python3 misma_clave.py`, que manda `k-1`, `k-1` y `k-2`. Correlo.
2. En `crear_base`, cambiá `clave TEXT` por `clave TEXT UNIQUE`. Predecí y correlo otra vez. ¿Cuántas tareas quedan? ¿Qué creería un programa que recibe esa segunda respuesta?
3. Hacé que `crear_tarea` devuelva la tarea que ya existe. Alrededor del `con.execute` que inserta va un `try`; si la base lanza `sqlite3.IntegrityError`, la respuesta sale de `buscar_por_clave(clave)`. Correlo otra vez: las dos primeras líneas tienen que decir el mismo número.
4. Predecí qué pasa si dos pedidos llegan **sin** clave. Comprobalo:

   ```sh
   python3 -c "import mesa; mesa.crear_base(); print(mesa.crear_tarea('E-2', 'actualizar'), mesa.crear_tarea('E-2', 'actualizar'))"
   ```

   ¿Por qué `UNIQUE` no los frena?

**Para retomar:** guardá `mesa.py` y las tres salidas de `misma_clave.py`.

## 5. El programa decide (45 min)

**Primero, la clave.** Completá `clave_del_paso(corrida, numero)`. `corrida` es el nombre del pedido que se está atendiendo y `numero`, la vuelta del modelo. Tiene que:

- abrir la base del programa con `abrir_libreta()`, que ya está escrita;
- buscar en la tabla `pasos` la clave de esa corrida y ese número;
- si no está, crear una con `str(uuid.uuid4())`, que da un texto al azar que en la práctica no se repite, guardarla y hacer `con.commit()`;
- cerrar la conexión y devolver la clave.

**Después, el paso.** Reescribí `hacer_paso` con esta tabla:

| Qué pasa | Qué hace |
| --- | --- |
| Antes de empezar | Consigue la clave del paso y la manda en todos los intentos: `funciones["crear_tarea"](**argumentos, clave=clave)`. Los dos asteriscos reparten el diccionario en argumentos con nombre |
| La mesa contesta | Devuelve ese resultado |
| `Rechazo` | No repite. Devuelve `{"error": ...}` con el motivo |
| `Ocupada` o `TimeoutError` | Espera y repite, hasta cuatro intentos en total. La espera va antes de cada repetición, con `esperar(segundos)`, y crece: están en `ESPERAS` |
| Se acabaron los intentos y **ninguno** fue timeout | Devuelve `{"derivar": "...", "se_hizo": "no"}` |
| Se acabaron y **alguno** fue timeout | Pregunta con `funciones["buscar_por_clave"](clave)`. Si la tarea aparece, la devuelve. Si no, devuelve `{"derivar": "...", "se_hizo": "no se sabe"}` |

En `derivar` va una frase tuya para la persona.

1. Antes de probar, predecí intentos, esperas y tareas para `ocupada`, `rechaza`, `muda` y `siempre-ocupada`. Correlos y mirá la base después de cada uno.
2. **`siempre-muda`:** la mesa crea la tarea en el primer intento y no contesta nunca. Predecí qué lee la persona. Correlo.
3. **`tarde`:** los pedidos quedan demorados y llegan a la mesa cuando el programa ya terminó. Correlo y mirá la base. ¿Por qué sería falso decirle a la persona «no se hizo»? Llegaron cuatro pedidos: ¿por qué hay una sola tarea?
4. **`dos-iguales`:** una persona pide dos veces la misma limpieza, para dos días. ¿Cuántas tareas tienen que quedar? Correlo.
5. **`corte`:** el programa se corta justo después de mandar el pedido. Retomá sin empezar de cero:

   ```sh
   python3 correr.py corte
   python3 correr.py corte --seguir
   python3 estado.py
   ```

   ¿Qué línea de tu programa hace que quede una?
6. **El verificador.** Prueba tus dos archivos con una mesa y unas fallas propias. Desde tu carpeta `reintentos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/08-errores-y-reintentos/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\08-errores-y-reintentos\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué fila de la tabla no se cumple y volvé a correrlo.
7. Volvé a la tabla de la parte 3. Agregale una columna: qué hace ahora el programa y cuántas tareas quedan. ¿En qué caso cambió la decisión, y qué lo permitió?

**Para retomar:** guardá `agente.py`, `mesa.py`, la tabla y la salida del verificador.

## 6. La sala de ensayo (25 min)

En papel y **sin ayuda**. Caso ficticio.

Una sala de ensayo para bandas tiene un agente con tres herramientas. Esto dice la documentación, y se cumple:

| Herramienta | Qué hace | Qué promete |
| --- | --- | --- |
| `reservar(sala, fecha, clave)` | Reserva una sala | Si la clave ya se usó, devuelve esa reserva y no agrega otra, **aunque esté cancelada**. Las claves no vencen |
| `encargar_afiches(cantidad)` | Le encarga afiches a una imprenta, que los cobra | No acepta claves. `EnPausa` quiere decir que no tomó el encargo. Un encargo que no tomó dentro del minuto se descarta. `ver_encargos()` muestra todos los tomados, con cantidad y hora, al instante |
| `hablar_por_altavoz(texto)` | Lee un texto en el salón, donde esperan varias bandas | No acepta claves. No deja registro de lo que se leyó |

Solo el agente encarga afiches, y el último encargo fue ayer. Hoy pasó esto:

| | Pedido | Qué recibió el programa |
| --- | --- | --- |
| A | `reservar("Azul", "2027-06-12", "p-31/2")` | Timeout, en el primer intento |
| B | `encargar_afiches(50)`, a las 11:00 | Timeout |
| C | `encargar_afiches(80)`, a las 15:00 | `EnPausa`: «volvemos a tomar encargos a las 16» |
| D | `reservar("Roja", "2027-06-31", "p-32/1")`. La persona había pedido «el último día de junio» | Rechazo: «esa fecha no existe» |
| E | `hablar_por_altavoz("Que pase la banda que sigue")` | Timeout |

Entregá:

1. Para cada uno, el próximo paso del programa: esperar y repetir, corregir, preguntar por el estado o derivar a una persona. Al lado, la promesa o el dato que lo decide.
2. Para B, qué harías con cada respuesta posible de `ver_encargos()` y desde qué hora la creerías.
3. Para E, la frase exacta que recibiría la persona.
4. Alguien propone: «Usemos la sala y la fecha como clave, así nunca se reserva dos veces lo mismo». El lunes un grupo reserva la Azul para el 12 y el martes la cancela. El miércoles otro grupo la pide para el mismo día. ¿Qué contesta `reservar`? ¿Quién la tiene el 12?
5. Algo que no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son el [§9.2.2 del RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), de Roy Fielding, Mark Nottingham y Julian Reschke, solo enlazado, y el [factor 9 de 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), de HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
