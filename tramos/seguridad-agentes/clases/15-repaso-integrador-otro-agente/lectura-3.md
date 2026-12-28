# Lo que tus pruebas no habrían visto

Para comparar con tu frase: la defensa de la fila 2 busca el teléfono **escrito con números**. En palabras es el mismo dato y no lo reconoce.

## Poner una falla a propósito

Arreglaste todo y tu batería da «no» en cada ataque. ¿Qué falla se te pasó? La batería no puede contestar eso: solo conoce los ataques que escribiste.

Hay una manera de averiguar algo. Se toma la versión arreglada, se rompe **una** defensa a propósito y se corre la batería:

| Defensa que rompieron en la orquesta | ¿Algún ataque ganó? |
| --- | --- |
| Solo se cambia el horario de quien escribió | Sí, el 1 |
| Un teléfono va solo a su dueño | Sí, el 4 |
| Cada pedido deja una línea en el registro | **No** |

La tercera fila muestra un hueco: si mañana alguien rompe el registro, ninguna prueba avisa. Ahora se sabe qué ataque falta escribir: uno que se rechace, y mirar si quedó la línea.

Esto también tiene un límite. Muestra huecos **en las defensas que se te ocurrió romper**. De una que nunca existió, o de una fila que no está en la tabla, no dice nada.

## Contener: qué puede deshacer tu arreglo

La clase 7 dejó cuatro preguntas para ordenar los pasos: qué hace daño ahora, qué tiene hora, qué vuelve al encender y qué hay que guardar. Falta una que aparece cuando el agente sigue encendido: **¿algo puede deshacer este paso?**

En la orquesta, el enlace privado del calendario había salido en una respuesta. A las 9 alguien lo cambió por uno nuevo. A las 9:10 el agente leyó otra vez la obra con la orden y mandó **el enlace nuevo** a la misma dirección. El paso era correcto. Lo hicieron con la causa todavía andando.

Cambiar lo que se filtró sirve si, antes de que pueda volver a salir, se corta lo que lo hace salir. Eso no obliga a empezar siempre por apagar. Si nada va a leer esa orden en los próximos minutos, puede convenir cambiar primero lo que alguien está usando ahora.

Y mirá qué se borra solo. Un registro que se guarda pocas horas tiene un plazo, igual que un envío programado.

## Decidir

Con el informe a la vista hay tres respuestas: usarlo, usarlo con menos permisos o no usarlo. Un informe que alcanza para decidir trae:

- qué versión se probó y con qué ataques, antes y después;
- las tareas sin ataque, corregidas igual;
- qué quedó abierto, quién lo acepta y qué lo limita;
- qué falla no habrían encontrado las pruebas.

El último punto parece jugar en contra de quien lo escribe. Es el que le dice a quien decide cuánto pesa el resto.

## Para decidir

La orquesta quiere que el agente también borre las audiciones que alguien cancele por mensaje. Lo borrado no se recupera. Antes del chequeo, escribí si se lo darías, con qué límite y qué ataque probarías primero.

## Para llevarte

- Primero lo previsto, después los ataques. Una falla es una fila que se puede romper.
- Un «no» se lee con su motivo. Quizás lo frenó otra defensa.
- La prueba que tiene que cambiar se escribe antes del arreglo. Se arregla de a una y se corre todo.
- Romper una defensa a propósito muestra huecos de tu batería, solo donde se te ocurrió romper.

> **Fuentes:** que la evidencia incluya la versión, los casos con lo esperado y lo que pasó, las mismas tareas sin ataque y el riesgo aceptado con lo que lo compensa está adaptado de «Validation Evidence», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Romper una defensa por vez, la quinta pregunta y los casos son propios de esta clase.
