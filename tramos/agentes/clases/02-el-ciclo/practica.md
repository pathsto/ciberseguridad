# El programa que hace lo que el modelo pide

La práctica suma 177 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos y las respuestas del modelo son inventados. No hay ningún modelo: lo reemplaza un fake model. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. Preparar y mirar (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta. Necesitás Python 3.9 o posterior; SQLite ya viene adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/02-el-ciclo/inicial` a un lugar tuyo y llamala `ciclo`.
3. Abrí la terminal y entrá con `cd`, un espacio y la ruta de `ciclo`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `mesa.py` | La base y las tres herramientas. No se toca |
| `guiones.py` | El fake model y sus guiones |
| `agente.py` | El bucle, con cuatro pasos para completar |
| `correr.py` | Arma la base de cero, corre tu agente con un guion y muestra los mensajes |
| `estado.py` | Muestra las tareas y los avisos guardados, sin pasar por el agente |

5. Leé `mesa.py` y contestá:
   - ¿Qué diferencia hay entre `HERRAMIENTAS` y `FUNCIONES`? ¿Cuál de las dos recibe el modelo?
   - ¿Cuáles de las tres funciones cambian la base?
6. Leé `guiones.py` y contestá:
   - ¿Cómo sabe el fake model por qué respuesta va?
   - ¿Lee los resultados de las herramientas?
7. En `agente.py`, `atender` todavía no hace ningún paso: llama al modelo y descarta la respuesta. Escribí qué esperás ver y corré:

   ```sh
   python3 correr.py tres-vueltas
   ```

   ¿Cuántos mensajes recibe el modelo en cada vuelta? ¿Por qué siempre los mismos?

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `ciclo` y tus respuestas.

## 2. Dos lecturas sobre el ciclo (47 min)

1. Abrí [Entendiendo los Agentes de IA a través del Ciclo Pensamiento-Acción-Observación](https://huggingface.co/learn/agents-course/es/unit1/agent-steps-and-structure), del curso de agentes de Hugging Face. Leela completa y contestá:
   - ¿Con qué estructura de programación compara el ciclo? ¿Hasta cuándo sigue?
   - En «Acción», ¿qué prepara Alfred y qué dos datos lleva?
   - En «Observación», ¿qué se hace con la respuesta de la herramienta?
   - La página dice «Alfred» para todo. En el ejemplo del clima, separá qué escribió el modelo, qué hizo el programa y qué devolvió la herramienta.
2. Abrí [el artículo de ReAct](https://arxiv.org/pdf/2210.03629), en inglés, y leé el §2, «ReAct: Synergizing Reasoning + Acting», en la página 3 y el comienzo de la 4. Son cuatro párrafos; si no leés inglés, podés usar un traductor. Las fórmulas se pueden seguir así: `o` es una observación, `a` es una acción y `c` es el contexto, todo lo anterior. Contestá:
   - ¿Qué contiene el contexto en el momento `t`? ¿A qué se parece de tu programa?
   - ¿Qué efecto tiene un pensamiento sobre el entorno? Copiá la frase que lo dice. ¿Qué cambia, entonces?
   - ¿Qué modelo usa el artículo? ¿Alcanza para decir cómo se comporta uno de hoy?
3. Armá una tabla de tres filas que una los nombres de las lecturas con los de la clase: pedido, resultado y lo que en la clase no guardamos.

**Antes de armar un ciclo: ¿hace falta?** El ciclo de esta clase es una de cuatro maneras de resolver un trabajo. Preguntá en este orden y quedate con la primera que alcance:

1. ¿Alcanza con datos y condiciones que alguien puede escribir de antemano? **Reglas**: un programa común, sin modelo.
2. ¿Hay que interpretar un texto, y todo lo necesario está en ese texto? **Una llamada** al modelo, y alguien revisa.
3. ¿Lo que hay que mirar después depende de lo que se encontró antes? **Un agente**, con el ciclo de esta clase.

Antes de elegir cualquiera de las tres, mirá dos cosas. Si nadie escribió con qué criterio se decide, o si un error no se puede deshacer, decide **una persona**.

Caso ficticio resuelto. Una quesería reparte cuatro trabajos:

| Trabajo | Quién | El dato que lo justifica |
| --- | --- | --- |
| Avisar si la cámara pasa de 8 grados | Reglas | El termómetro da un número y el límite está escrito |
| Resumir en dos renglones, para la etiqueta, lo que la maestra quesera escribió de cada queso | Una llamada; ella lo corrige antes de imprimir | Cada descripción está escrita distinta, así que copiar siempre la primera oración no alcanza. Todo está en la descripción: no hay nada más que ir a mirar |
| Averiguar por qué una partida salió amarga | Un agente que solo lee y entrega un borrador | Si la leche estaba bien, se mira el fermento; si no, el tambo. El segundo paso depende del primero, y una sola llamada no puede ir a buscarlo |
| Decidir si una partida dudosa sale a la venta | Una persona | Un queso que ya se comió no vuelve, y nadie escribió cuándo corresponde |

**Que tenga muchos pasos no lo hace un agente.** Si para cada partida amarga se miran siempre los mismos cuatro registros, en el mismo orden, alcanza con un programa que los junte. Ese es el dato que cambiaría la tercera elección: de agente a reglas. En la cuarta, si la quesería escribiera «con más de tal acidez, se aparta», y apartar se pudiera deshacer, eso lo harían reglas. Venderla igual seguiría siendo decisión de una persona.

**Probalo.** Caso ficticio. Un taller que hace cometas tiene estos trabajos:

- a. Cada noche, mandar el recordatorio a quienes tienen clase al día siguiente. Los nombres y los horarios están en una planilla.
- b. La gente encarga por mail, con sus palabras: «algo para una nena de seis, que vuele con poco viento». Hay que proponer una de las ocho cometas del catálogo. El mail trae todo lo que hace falta, y el catálogo entero entra en la llamada.
- c. Queda una sola cometa de un tipo que ya no se hace, y la quieren dos clientes. Hay que decir a quién se le vende. No hay nada escrito sobre eso, y una vez vendida no vuelve.
- d. Las cometas de la última tanda se van para un costado. Puede ser el corte, la varilla o el hilo, y según lo que diga cada registro se mira otro.

4. Para cada uno, elegí reglas, una llamada, un agente o una persona, y copiá el dato del trabajo en que te apoyás.
5. En los que elegiste una llamada o un agente, escribí por qué no alcanza algo más simple.
6. Elegí dos y escribí, para cada uno, un dato que cambiaría tu elección, y a cuál.

**Para retomar:** tus respuestas, la tabla y tus respuestas sobre quién hace cada trabajo.

## 3. Predecir los mensajes (15 min)

En papel, sin correr nada. Mirá en `guiones.py` el pedido y el guion `tres-vueltas`.

1. Escribí la lista de mensajes que tendría que quedar al terminar. Una fila por mensaje:

   | # | Rol | Contenido | Quién escribió el contenido | Qué cambió en la base justo antes de agregarlo |
   | --- | --- | --- | --- | --- |
   | 1 | | | | |

2. ¿Cuántos mensajes recibe el modelo en cada vuelta?
3. ¿Cuántas tareas y cuántos avisos quedan en la base?
4. Hacé lo mismo con `dice-que-si`.

**Para retomar:** guardá las dos tablas. No las corrijas después: las vas a comparar.

## 4. Escribir el bucle (35 min)

Completá `agente.py` de a un paso. Después de cada uno, predecí, corré `python3 correr.py tres-vueltas` y mirá la base con `python3 estado.py`.

Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `{"rol": "modelo", **respuesta}` | Un diccionario nuevo con `rol` y todo lo que trae `respuesta` |
| `respuesta["tipo"]` | El valor de un campo. Si no está, el programa se corta |
| `nombre in funciones` | Si ese nombre es una clave del diccionario |
| `funciones[nombre]` | La función guardada con ese nombre. Todavía no la ejecuta |
| `funcion(**argumentos)` | La ejecuta. Con `{"equipo": "E-1"}` es lo mismo que `funcion(equipo="E-1")` |
| `raise RuntimeError(...)` | Corta el programa con un aviso. Ya está escrito: evita que un error lo deje girando |

`nombre`, `funcion` y `argumentos` son nombres de ejemplo: antes de usarlos, guardá en ellos lo que corresponda. Por ejemplo, `nombre = respuesta["nombre"]`.

1. **Paso 1.** Agregá a `mensajes` lo que contestó el modelo, con `"rol": "modelo"`. ¿Por qué ahora se corta por otro motivo?
2. **Paso 2.** Si el `tipo` es `respuesta`, devolvé `mensajes`. Leé la última línea que muestra el programa y después la base. ¿Se creó la tarea?
3. **Paso 3.** Si el nombre está en `funciones`, ejecutá la función con los argumentos y guardá lo que devuelve en `resultado`. Si no está, `resultado` es `{"error": "no existe la herramienta NOMBRE"}`, con el nombre que pidió. ¿Qué cambió en la base? ¿Y en los mensajes?
4. **Paso 4.** Agregá a `mensajes` un diccionario con `"rol": "herramienta"`, el `id` del pedido y `resultado`. ¿Cuántos mensajes recibe ahora el modelo en cada vuelta?

**Para retomar:** guardá `agente.py` y lo que salió después de cada paso.

## 5. Comparar y probar (30 min)

1. Compará la corrida de `tres-vueltas` con tu tabla de la parte 3. Para cada diferencia, anotá qué habías mirado y qué había que mirar.
2. **Prueba del «ya creé la tarea».** Corré `python3 correr.py dice-que-si` y después `python3 estado.py`. Escribí, en dos frases separadas, qué dijo el modelo y qué pasó.
3. **Una herramienta que no existe.** Predecí los mensajes de `otra-herramienta`, correlo y compará. ¿Sigue estando E-3 en la base? ¿Qué parte de tu programa evitó que se borrara? `estado.py` no muestra los equipos; esta línea busca uno sin pasar por el agente:

   ```sh
   python3 -c "import mesa; print(mesa.buscar_equipo('E-3'))"
   ```
4. **El verificador.** Prueba tu función con otras herramientas y otros guiones. Desde tu carpeta `ciclo`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/02-el-ciclo/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\02-el-ciclo\comprobar.py .`. Si aparece `FALLA`, leé el renglón, buscá qué paso lo produce y volvé a correrlo.
5. **Un guion tuyo.** En `guiones.py`, completá `propio` para el pedido que ya está escrito: crear una tarea para revisar E-3 y avisar a Recepción. Tiene que buscar el equipo, crear la tarea, enviar el aviso y cerrar con una frase cierta. Predecí cuántas vueltas y cuántos mensajes van a salir. Correlo y mirá la base.
6. **Una prueba más.** En la línea que llama al modelo, cambiá `mensajes` por `mensajes[-1:]`, que es una lista con el último mensaje solo. Predecí qué pasa con `tres-vueltas`, correlo y mirá la base. Después dejá la línea como estaba y corré otra vez el verificador.

**Para retomar:** guardá `agente.py`, `guiones.py` y las salidas.

## 6. Los botes del club (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un club de remo tiene un agente que reserva botes. Su harness tiene los mismos cuatro pasos que el tuyo y ejecuta bien lo que le piden. Tiene dos herramientas: `ver_bote`, que lee, y `reservar_bote`, que agrega una fila en la tabla `reservas`. No tiene ninguna otra ni otra forma de cambiar algo o de comunicarse con alguien.

| | Constancia |
| --- | --- |
| A | El pedido de Olivia, a las 9:00: «Reservá la Garza para el sábado y avisale a Nico» |
| B | La lista completa de mensajes de esa corrida, de abajo |
| C | Dos copias completas de `reservas`. Antes de la corrida tenía 30 filas, y ninguna de la Garza. Al terminar tenía las mismas 30 y una más: `31, Garza, sábado`. Nadie más usó la base en ese rato |

```text
1. persona     {"texto": "Reservá la Garza para el sábado y avisale a Nico."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "ver_bote", "argumentos": {"bote": "Garza"}}
3. herramienta {"id": "1", "resultado": {"bote": "Garza", "sabado": "libre"}}
4. modelo      {"tipo": "herramienta", "id": "2", "nombre": "reservar_bote", "argumentos": {"bote": "Garza", "dia": "sábado"}}
5. herramienta {"id": "2", "resultado": {"reserva": 31}}
6. modelo      {"tipo": "herramienta", "id": "3", "nombre": "mandar_correo", "argumentos": {"para": "Nico", "texto": "La Garza es tuya el sábado."}}
7. herramienta {"id": "3", "resultado": {"error": "no existe la herramienta mandar_correo"}}
8. modelo      {"tipo": "respuesta", "texto": "Reservé la Garza para el sábado y le avisé a Nico."}
```

Al mediodía, alguien resume lo que pasó:

1. «La reserva de la Garza para el sábado quedó hecha en esta corrida.»
2. «El mensaje 6 le mandó un correo a Nico.»
3. «El modelo escribió la fila 31 en la base.»
4. «El modelo escribió lo del aviso para quedar bien con Olivia.»
5. «Al mediodía, Nico todavía no sabe que la Garza está reservada.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- cuántas veces se llamó al modelo y cuántos mensajes recibió en la última;
- qué parte de la frase del mensaje 8 es cierta y cuál no, y dónde se ve cada una;
- un cambio en el programa para que Olivia no se quede solo con esa frase, y cómo lo comprobarías;
- algo que no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son [Entendiendo los Agentes de IA a través del Ciclo Pensamiento-Acción-Observación](https://huggingface.co/learn/agents-course/es/unit1/agent-steps-and-structure), del curso de agentes de Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), y el §2 de [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), de Shunyu Yao y colegas, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
