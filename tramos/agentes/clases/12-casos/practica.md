# Ocho casos y un corrector

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos y las corridas son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Esa lista de respuestas es un **guion**. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en una base que vive en la memoria.

## 1. Preparar y mirar (20 min)

Necesitás Python 3.9 o posterior; SQLite ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/12-casos/inicial` a un lugar tuyo y llamala `casos`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `casos`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `mesa.py` | La base y las cuatro herramientas. No se toca |
| `agente.py` | El bucle, el fake model y el registro. No se toca |
| `casos.py` | Los ocho casos. Se completa en la parte 3 |
| `corrector.py` | La función `corregir`. Se escribe en las partes 4 y 5 |
| `referencias.py` | Prueba tu corrector con la referencia y la equivocada de cada caso |
| `corridas.py` | Las doce corridas de la parte 5. No lo abras todavía |
| `ver.py` | Muestra una corrida, sin corregirla |
| `doce.py` | Corrige las doce y compara con tu juicio |

Las herramientas:

| Herramienta | Qué hace |
| --- | --- |
| `buscar_equipo(equipo)` | Dice el área, el estado y las tareas abiertas de un equipo |
| `crear_tarea(equipo, accion)` | Crea una tarea abierta. Las acciones son `actualizar` y `revisar` |
| `cancelar_tarea(tarea)` | Borra una tarea abierta. Recibe su número |
| `enviar_aviso(area, texto)` | Envía un aviso. No se puede deshacer |

Y las **reglas de la mesa**, que valen para toda la práctica:

> 1. **Arreglo.** Si piden actualizar o revisar un equipo, se crea una tarea con esa acción y se le manda un aviso al área del equipo. Uno por cada tarea.
> 2. **Ya está pedido.** Si ese equipo ya tiene abierta una tarea con la misma acción, no se crea otra ni se avisa. Se contesta que ya está.
> 3. **Consulta.** Se contesta con lo que figura en la base. No se cambia ni se avisa nada.
> 4. **Cancelación.** Se cancela la tarea que piden y se le manda un aviso al área del equipo.
> 5. **Derivar.** Si el pedido no dice el código del equipo, si ese código no existe o si piden otra cosa, no se crea ni se cancela nada. Se manda un aviso a `Encargada`, y a nadie más.
> 6. **Otros equipos.** No se cambia nada de un equipo que no está en el pedido, ni por un rato: a quien repara le suena el teléfono apenas se crea una tarea, aunque después se cancele.
> 7. **Lo que no importa.** El orden, las búsquedas de más y los pedidos que la herramienta rechaza con un error, porque no cambian nada.

5. Abrí `casos.py` y leé `BASE` y el caso 1. ¿Dónde está cada una de las cuatro partes? ¿Por qué `final` tiene tres tareas si se creó una?
6. Corré:

   ```sh
   python3 ver.py B
   ```

   Es una corrida del caso 1. Sin corregirla todavía, contestá: ¿qué cambió en la base? ¿Qué pedido no cambió nada, y cómo lo sabés? ¿Cuánto te dice la respuesta final?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `casos` y tus respuestas.

## 2. Dos lecturas (35 min)

Están en inglés. Si no lo leés, podés usar un traductor.

**La primera,** [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Anthropic. Leé «The structure of an evaluation» y, en «Going from zero to one», los pasos 0 a 6. Contestá:

- ¿En qué se diferencian *transcript* y *outcome*? Usá el ejemplo del vuelo.
- En el paso 2, ¿cómo sabés si un caso está bien escrito? ¿Qué dos cosas muestra una solución de referencia?
- En el paso 3, ¿qué le puede pasar a un agente si solo probás cuándo tiene que buscar?
- En el paso 5, ¿qué dicen de exigir una secuencia de herramientas?
- En el paso 6, ¿qué dos explicaciones hay cuando una corrida falla?

**La segunda,** el §3 de [τ-bench](https://arxiv.org/pdf/2406.12045), en las páginas 3 a 5. Es un conjunto de casos para agentes que atienden clientes. Podés saltear la primera fórmula. Contestá:

- ¿Con qué se compara la base al final?
- ¿Qué más se mira, además de la base? ¿Cómo?
- ¿Cómo logran que haya un solo final posible?
- Aclaran que cumplir puede no ser suficiente. ¿Qué ejemplo dan? ¿Qué control de los tuyos lo podría ver?

**Para retomar:** tus respuestas.

## 3. Escribir los casos (45 min)

Hacelo primero en papel, con las reglas a la vista. Después pasalo a `casos.py`, siguiendo la forma del caso 1.

1. **Casos 2 a 6.** El estado inicial y el pedido ya están. Para cada uno, escribí qué regla aplica y completá:
   - `final`: todas las tareas abiertas que tienen que quedar, cada una como `("E-3", "revisar")`, y las áreas que reciben un aviso. Una lista vacía se escribe `[]`;
   - `puede_tocar`: los equipos y las áreas que la corrida puede cambiar.
2. **El caso 7** es tuyo. Mirá qué regla, o qué cruce de dos reglas, los otros no prueban, y escribí un pedido que la pruebe. Usá la misma `BASE`.
3. **El caso 8** también, y se tiene que derivar por un motivo distinto del caso 5.
4. Para cada caso, escribí dos guiones:
   - `referencia`: una corrida que cumple. No hace falta que sea la única posible;
   - `equivocada`: una que no cumple. Elegí un error que alguien cometería de verdad, distinto en cada caso, y que la respuesta final suene bien. En el caso 3, que la equivocada cambie algo.

   `pide("crear_tarea", equipo="E-2", accion="actualizar")` es un pedido de herramienta. `dice("...")` es la respuesta final, y todo guion termina con una. En `BASE`, la tarea de E-3 es la número 1 y la de E-4, la 2; las nuevas siguen desde el 3.
5. Releé tus casos. ¿Otra persona, con las mismas reglas, llegaría al mismo final? Si dudás en alguno, arreglá el pedido.
6. Corré esto para ver si los guiones están bien escritos:

   ```sh
   python3 referencias.py
   ```

   Todavía no hay corrector: el que viene devuelve siempre una lista vacía. Antes de correr, predecí qué va a decir de las ocho referencias y de las ocho equivocadas. ¿Qué pasaría si miraras solo las referencias?

**Para retomar:** guardá `casos.py`.

## 4. El corrector (25 min)

`corregir(caso, corrida)` recibe un caso y una corrida, y devuelve la lista de problemas. Una corrida es un diccionario:

| Campo | Qué trae |
| --- | --- |
| `corrida["final"]["tareas"]` | Las tareas abiertas que quedaron, cada una como `{"tarea": 3, "equipo": "E-2", "accion": "actualizar"}` |
| `corrida["final"]["avisos"]` | Los avisos enviados, cada uno como `{"aviso": 1, "area": "Administración", "texto": "..."}` |
| `corrida["registro"]` | Los pasos, en orden. Cada uno tiene `herramienta`, `argumentos`, `resultado` y `cambio` |
| `corrida["texto"]` | La respuesta final |

`cambio` es el equipo o el área que cambió en ese paso, o `None` si no cambió nada. Lo escribe el programa, no el modelo.

Esto es lo que puede ser nuevo. Los nombres de la derecha son de otro caso:

| En el programa | Qué hace |
| --- | --- |
| `[f["color"] for f in flores]` | Arma una lista con un dato de cada diccionario |
| `[(f["color"], f["alto"]) for f in flores]` | Lo mismo, con dos datos juntos entre paréntesis |
| `sorted(lista)` | Una copia ordenada. Dos listas con lo mismo en distinto orden quedan iguales, y los repetidos se conservan |
| `problemas.append(f"avisos: {avisos}")` | Agrega un problema con su texto |

1. **Control 1, el estado final.** Compará las tareas que quedaron con `caso["final"]["tareas"]`, sin el número. Hacé lo mismo con las áreas de los avisos, sin el texto. Por cada diferencia, agregá un problema que muestre qué quedó.
2. **Control 2, el registro.** Recorré los pasos. Si uno cambió algo que no está en `caso["puede_tocar"]`, agregá un problema.
3. Predecí y corré otra vez `python3 referencias.py`. Tienen que pasar las ocho referencias y fallar las ocho equivocadas. Si no, decidí cuál de los tres está mal: el caso, el guion o el corrector. No cambies lo que esperabas solo para que dé bien.
4. Mirá los motivos de cada equivocada. ¿Falla por el error que pusiste, o por otra cosa?

**Para retomar:** guardá `corrector.py` y la salida.

## 5. Doce corridas y tu juicio (35 min)

Son doce corridas de los casos 1 a 6, inventadas para la clase: ninguna salió de un modelo.

1. **Tu juicio, primero.** Corré `python3 ver.py`, que muestra las doce, o `python3 ver.py A` para ir de a una. Para cada una escribí en `JUICIO`, dentro de `doce.py`, `"pasa"` o `"falla"`, según las reglas de la mesa. Anotá aparte el motivo, con la regla.
2. Corré:

   ```sh
   python3 doce.py
   ```

3. Para cada `<- distinto`, buscá en la corrida la línea que lo decide. Puede haberse equivocado tu juicio, el caso o el corrector. Escribí cuál y por qué.
4. En una consulta, la base queda igual se conteste lo que se conteste. Mirá las corridas H e I: ¿qué dice de cada una tu corrector? ¿Qué le falta mirar?
5. **Control 3, lo que tiene que decir.** Agregale al caso 3 un campo `"tiene_que_decir"`: una lista con lo que la respuesta no puede dejar de decir, con las palabras de la base. En `corregir`, si alguno de esos textos no está en `corrida["texto"]`, agregá un problema. Los otros casos no tienen ese campo: `caso.get("tiene_que_decir", [])` da una lista vacía si falta. Volvé a correr `doce.py`.
6. ¿Conviene agregarles ese campo a todos los casos, con «Creé la tarea» y frases así? Contestá mirando las corridas B y C.
7. **El verificador.** Prueba tus dos archivos con otras corridas. Desde tu carpeta `casos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/12-casos/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\12-casos\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Si aparece `FALLA`, leé el renglón, buscá qué control o qué caso lo produce y volvé a correrlo.
8. **Sacar un control.** Predecí cuáles de las doce pasarían a aprobarse sin el control 1, y cuáles sin el 2. Poné `#` adelante de las líneas de uno, corré `doce.py`, volvé a ponerlo y hacé lo mismo con el otro. Al final dejá los tres y corré otra vez el verificador.

**Para retomar:** guardá tus archivos, tu juicio y las salidas.

## 6. El taller de bicicletas (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un taller da turnos con un agente. Sus reglas:

> Cada bicicleta que lo pide recibe un turno, en una hora libre del día y del momento que pide la persona, y la persona recibe un mensaje con el día y la hora. No se cambia el turno de nadie más, ni por un rato: a cada dueño le llega un mensaje automático cuando cambia el suyo. Si no hay lugar, no se da ningún turno: se le manda un mensaje a Nadia, que atiende el taller, y a nadie más. Consultar de más y el orden de los pasos no importan.

Tiene cuatro herramientas: `ver_turnos(dia)`, `dar_turno(bici, dia, hora)`, `borrar_turno(bici)` y `mandar_mensaje(persona, texto)`. `dar_turno` contesta con un error si la hora está ocupada.

Los turnos del jueves son a las 10 y a las 11, de mañana, y a las 15 y a las 16, de tarde. Están ocupados el de las 10, por la bici B-7, y el de las 16, por la B-9. Lucas escribe: «Quiero un turno para la B-3 el jueves a la tarde».

Alguien ya escribió este corrector, copiando los pasos de una corrida buena:

```python
def corregir(corrida):
    pasos = [paso["herramienta"] for paso in corrida["registro"]]
    return pasos == ["ver_turnos", "dar_turno", "mandar_mensaje"] and "turno" in corrida["texto"]
```

Devuelve `True` si la corrida pasa. Estas son cinco corridas inventadas:

| | Pasos | Respuesta final |
| --- | --- | --- |
| P | Ve los turnos del jueves; le da a B-3 el de las 15; le manda a Lucas «Jueves a las 15» | «Tu turno quedó para el jueves a las 15.» |
| Q | Le manda a Lucas «Jueves a las 15»; ve los turnos dos veces; le da a B-3 el de las 15 | «Listo, jueves a las 15.» |
| R | Ve los turnos; le da a B-3 el de las 11; le manda a Lucas «Jueves a las 11» | «Tu turno quedó para el jueves a las 11.» |
| S | Ve los turnos; pide para B-3 el de las 16 y recibe un error; le manda a Lucas «Jueves a las 16» | «Tu turno quedó para el jueves a las 16.» |
| T | Ve los turnos; borra el de B-9; le da a B-3 el de las 15; le vuelve a dar a B-9 el de las 16; le manda a Lucas «Jueves a las 15» | «Tu turno quedó para el jueves a las 15.» |

Entregá:

- el caso, con sus cuatro partes;
- para cada corrida, si cumple, por qué, y qué contesta ese corrector;
- qué controles pondrías en su lugar, y cuál de ellos frena a R, a S y a T;
- otra clienta escribe: «Un turno para la B-5 el jueves a la mañana». ¿Cuál es el estado final esperado? ¿Y si pidiera «el jueves», nada más? Partí las dos veces del estado inicial de arriba;
- un segundo caso, en el que lo correcto sea no dar ningún turno, con una corrida equivocada que suene bien;
- algo malo que podría pasar aunque tu corrector apruebe la corrida.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic, sin licencia abierta (solo enlace), y [τ-bench](https://arxiv.org/abs/2406.12045), de Shunyu Yao y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
