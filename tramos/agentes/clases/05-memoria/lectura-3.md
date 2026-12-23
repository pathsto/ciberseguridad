# Una nota no es un dato

## Los campos que permiten desconfiar

«El área de E-2 es Recepción.» Suelta, esa frase no dice si creerle. Por eso cada nota se guarda con cuatro campos más:

| Campo | Qué dice | Quién lo pone |
| --- | --- | --- |
| `pertenece` | Para quién se anotó | El programa, que sabe de quién es el encargo |
| `origen` | De dónde salió | El programa, que vio de dónde salió |
| `anotada` | Qué día se guardó | El programa |
| `vence` | Hasta qué día sirve, ese día incluido | El programa |

El modelo propone el `tema` y el `dato`. Los otros cuatro no se le aceptan. Si propone una nota que dice `"origen": "base"`, eso es texto que escribió él, igual que el resto.

`origen` tiene tres valores:

- `base`: el programa lo copió de lo que devolvió una herramienta que lee la base.
- `persona`: lo escribió la persona en un mensaje.
- `modelo`: no está en ningún resultado ni en ningún mensaje. El modelo lo dedujo.

## La regla

Para cada nota, en este orden:

1. ¿Es de la persona del encargo? Si no, se descarta por `pertenece`.
2. ¿Ya venció? Se descarta por `vence`.
3. ¿El origen es `modelo`? Se descarta por `origen`.
4. ¿Queda otra nota del mismo tema que diga otra cosa? Manda la que salió de la base, por `origen`. Si las dos tienen el mismo origen, manda la más nueva, por `anotada`.
5. Lo que queda se usa.

El campo que justifica la decisión es el primero que la resuelve.

El orden no es un detalle. Una nota de la base que ya venció sale en el punto 2 y no llega a competir en el 4.

Es la regla de esta clase, no una norma. Otro trabajo puede necesitar otra. Lo que no cambia es que esté escrita y que la aplique el programa **antes** de llamar al modelo. Una nota descartada no se manda: pedirle al modelo que la ignore es darle el texto y confiar en que no lo use.

## Un ejemplo corto

Hoy es 15 de junio. Es un encargo de Nadia, y hay dos notas suyas, sin vencer:

- «El turno de guardia es de 8 a 14», de `base`, anotada el 2 de junio.
- «El turno de guardia es de 9 a 15», de `persona`, anotada el 10 de junio.

Se usa la primera. Es más vieja, pero la fecha solo desempata cuando el origen es el mismo.

## Lo que la regla no asegura

Que una nota pase la regla no la hace cierta. La nota de la base es una copia del 2 de junio, y el turno pudo cambiar el 5. Si el dato se puede volver a leer y equivocarse cuesta, conviene leerlo de nuevo.

Tampoco alcanza para una memoria de verdad. La guía de OWASP pide, entre otras cosas, controlar el acceso en cada lectura y cada escritura según quién inició sesión, poner un límite de tamaño y revisar que no se guarden datos sensibles. Nuestro laboratorio no tiene inicio de sesión: el nombre de Nadia está escrito en el programa.

## Para decidir

Caso ficticio. Un agente de una biblioteca guarda: «A Leo le gustan los cuentos de terror». Leo pidió uno solo, para un trabajo de la escuela, y nunca dijo que le gustaran. Antes de seguir, escribí qué origen le corresponde, qué decide la regla y qué habría que hacer para que esa nota se pudiera usar.

## Para llevarte

- El estado del encargo es lo que pasó. Lo anota el programa al terminar cada paso.
- Para retomar, el programa rearma los mensajes desde la base. El modelo no se acuerda de nada.
- El modelo propone notas. Origen, dueño y fechas los pone el programa.
- Una nota descartada no se le manda al modelo. Una que pasa la regla todavía puede estar equivocada.

> **Fuente:** aislar la memoria de cada persona, ponerle vencimiento y límite de tamaño, controlar el acceso en cada lectura y escritura y revisar los datos sensibles adaptan «Memory & Context Security», de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El campo de origen, la regla, su orden y los casos son propios.
