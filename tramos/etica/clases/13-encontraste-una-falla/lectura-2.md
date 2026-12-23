# Qué se publica y con cuánto detalle

Avisar en privado no cierra la pregunta. Quienes usan el programa también están en riesgo, y todavía no lo saben. ¿Cuándo se enteran, y de qué?

## Tres maneras

| Manera | Qué se hace | Su problema |
|---|---|---|
| **Privada** (*private*) | Se avisa al fabricante, y él decide si se publica | Si no contesta o no quiere arreglarla, quizás nadie se entere nunca |
| **Completa** (*full*) | Se publica todo apenas se encuentra | Quien quiera hacer daño recibe los pasos, muchas veces antes de que haya arreglo |
| **Coordinada** (*coordinated*) | Se avisa en privado, se acuerda una fecha y se publica cuando hay arreglo. Si la fecha no se cumple, quien avisó puede publicar igual | Hay que decidir cuánto esperar |

La tercera busca un punto medio. OWASP, una comunidad que publica guías de seguridad, dice que la segunda es muy discutida y que conviene dejarla como último recurso.

## Dos tamaños de aviso público

- **Una advertencia sin detalles** dice qué programa y qué versiones, qué puede pasar y **qué hacer hoy**. No cuenta los pasos.
- **Publicar todo** suma los pasos y la explicación técnica.

Los pasos les sirven a dos grupos. A quien se defiende le permiten comprobar si está expuesto y si el arreglo funciona. A quien ataca le ahorran trabajo.

La advertencia tampoco es gratis. Nombrar la función donde está la falla alcanza para que alguien con experiencia la busque. La guía de CERT/CC lo resume en un consejo: no insinuar que existe una falla y dejarlo ahí. **Si nadie puede hacer nada con el mensaje, solo ayuda a quien ataca.**

## Un caso para completar

Caso ficticio. Un programa para clubes tiene una falla: sin contraseña se pueden borrar las reservas de las canchas. No hay arreglo. Las reservas por internet se pueden apagar desde la configuración, y así la falla no se repite. Alguien ya la está usando.

Primer texto:

> Hay algo muy grave en las reservas. Pronto, más noticias.

Segundo texto:

> Clubes que usan la versión 5: alguien puede borrar reservas sin contraseña. Todavía no hay arreglo. Apaguen «Reservas por internet», en Configuración, y anótenlas en papel. Avisaremos cuando salga la versión corregida.

Completá en tu hoja, antes de seguir:

- Con el primer texto, un club puede hacer ____. Quien quiera atacar se entera de ____.
- Con el segundo, un club puede hacer ____. Quien quiera atacar se entera de ____.
- El segundo vale la pena porque ____.

Guardá lo que escribiste para el chequeo.

> **Fuente:** las tres maneras: «Methods of Disclosure», en [Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen en una tabla. No insinuar: «Releasing Partial Information Can Help Adversaries», en [Disclosure Timing](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/disclosure_timing/), de CERT/CC, en inglés, solo enlace. El caso es propio.
