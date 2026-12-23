# Menos herramientas, y más chicas

## Lo que no está no se puede usar

Antes de controlar cada pedido, conviene achicar lo que se puede pedir. Al agente de la mesa de ayuda le fueron sumando funciones y ya tiene ocho. Para cada una, tres preguntas:

1. **¿El trabajo la necesita?** No si alguna vez podría servir: si su trabajo de hoy la usa. Si no, sale.
2. **¿Hace una sola cosa?** Una herramienta **abierta** recibe un texto y lo ejecuta: un comando, una dirección web, una instrucción SQL. Sirve para lo que hacía falta y para todo lo demás. Se cambia por otra que haga solo lo que hacía falta.
3. **¿Con qué permisos corre?** Si solo tiene que leer, que use una conexión que no pueda escribir. Así, un error adentro de la función tampoco cambia nada.

## Un caso resuelto

Entre las ocho está `consultar_base(sql)`. La agregaron para ver si un equipo ya tiene tareas abiertas. El nombre dice «consultar», pero ejecuta cualquier instrucción que el modelo escriba: también una que borre.

1. **¿Hace falta?** Lo que hace falta es ver las tareas abiertas de un equipo. Eso sí.
2. **¿Hace una sola cosa?** No: es abierta.
3. **El cambio:** `ver_tareas(equipo)`. La consulta la escribe una persona, una vez, y queda fija. El modelo elige solo el equipo.
4. **Los permisos:** solo lee, así que usa una conexión de solo lectura.

¿Y si se dejara `consultar_base` y el programa revisara el texto, para aceptar solo las que empiecen con `SELECT`? Seguiría pudiendo leer cualquier tabla, por ejemplo la de contactos. Y habría que acertar con todas las formas de escribir una instrucción. Con `ver_tareas` no hay texto que revisar.

Hay otra ventaja. En la función nueva, un argumento es un dato con nombre: `equipo`. Recién ahora el programa puede compararlo con el de la tarea.

## Leer también cuenta

Una herramienta que solo lee parece inofensiva. Pero lo que devuelve va a la lista de mensajes, y de ahí puede terminar en una respuesta o en un aviso. Si el trabajo no usa los números internos de las personas, `ver_contactos` sale, aunque no cambie nada.

## Un caso para completar

Caso ficticio. Un taller de costura tiene un agente que le contesta a cada clienta o cliente si **su** prenda está lista. Nada más. Completá la última fila:

| Herramienta | ¿Se queda? | Por qué |
| --- | --- | --- |
| `ver_prenda(numero)` | Sí | Es su trabajo, y hace una sola cosa |
| `marcar_entregada(numero)` | No | Cambia un dato, y contestar no lo necesita |
| `abrir_archivo(ruta)`, que se usa para leer el horario del taller | ______ | ______ |

Escribí también una razón que alguien podría dar para dejarla como está, y qué le contestarías.

> **Fuente:** dar el mínimo de herramientas, que cada una tenga el mínimo de funciones, evitar las abiertas y darles los mínimos permisos en los otros sistemas adaptan las medidas 1 a 4 de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias y en forma de preguntas. Los casos y las herramientas son propios.
