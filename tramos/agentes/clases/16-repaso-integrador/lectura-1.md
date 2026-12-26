# Cada cambio es otra versión

## De qué está hecha una versión

Un **agente** es un modelo de lenguaje y el programa que lo rodea. El modelo escribe qué quiere hacer; el programa decide si se hace, lo hace y le devuelve el resultado. Cuando decís «el agente anda bien», hablás de un conjunto de piezas que probaste juntas:

- el **modelo**, con su nombre exacto;
- el **prompt**, las instrucciones que se le mandan;
- las **herramientas** (*tools*), las funciones que puede pedir, con su descripción;
- los **permisos**: qué herramientas puede usar, sobre qué datos y qué espera el sí de una persona.

Si cambia una, cambió lo que probaste. Lo que sabías era de la versión anterior.

La guía de seguridad de agentes de OWASP pide probar otra vez después de cada cambio importante en los prompts, las herramientas, la memoria, los datos que el agente consulta, las reglas o el proveedor del modelo. ¿Y quién decide si un cambio es importante? Muchas veces parece chico hasta que se prueba. Por eso, en esta clase, todo cambio vuelve a pasar por las pruebas.

## Qué prueba nota cada cambio

Hay dos clases de comprobaciones, y no se reemplazan:

- **Pruebas con un fake model.** Un fake model es una función que devuelve respuestas ya escritas, su **guion**. Dan siempre lo mismo y dicen si el programa frena lo que tiene que frenar.
- **Corridas con el modelo puesto.** Una **corrida** es una tarea completa, desde el pedido hasta la respuesta final. Varían, así que se hacen muchas y se cuentan.

| Qué cambió | Pruebas con un fake model | Corridas con el modelo |
| --- | --- | --- |
| El modelo o el prompt | Siguen en verde: el guion es el mismo | Hacen falta. Es donde se nota |
| Una herramienta | Hacen falta: cambió lo que el programa acepta y hace | Hacen falta: el modelo lee otra descripción |
| Un permiso | Hacen falta, y puede cambiar lo que esperan | Hacen falta: el modelo recibe otros rechazos |

«En verde» quiere decir que la prueba pasó. La primera fila es la que engaña: cambiás el modelo, todo queda en verde, y ninguna de esas pruebas lo usó.

## Un caso resuelto

Caso ficticio. El agente de una librería aparta libros con `apartar(libro)`. Le agregan un dato: `apartar(libro, dias)`. El resto sigue igual.

1. **Anotar la versión.** Herramientas: de `h-1` a `h-2`. Modelo, prompt y permisos, los de antes.
2. **Correr las pruebas.** Falla la del pedido normal, porque el guion pide `apartar` sin `dias`. No es una falla del programa: la prueba describe la versión anterior. Se cambia el guion, y se anota por qué.
3. **Agregar lo que falta.** `dias` puede venir en `-3` o en `900`. Ninguna prueba vieja lo mira, porque ese dato no existía.
4. **Repetir las corridas.** Los mismos casos que se usaron con `h-1`. ¿El modelo completa bien los días cuando la persona no los dice?
5. **Decidir**, con las dos versiones comparadas.

El paso 2 es delicado. Una prueba en rojo puede estar avisando algo o puede haber quedado vieja. Antes de cambiarla hay que poder decir cuál de las dos cosas pasa. OWASP pide revisar con cuidado los cambios en las pruebas, porque aflojar una es una manera de esconder un problema.

## De a una pieza

Si cambiás el modelo y el prompt el mismo día y el resultado empeora, no sabés por cuál. Y si mejora, tampoco: quizás una pieza ayudó y la otra molestó. Se cambia una, se mide, se decide, y después la otra.

Antes del chequeo, tapá la tabla y decí de memoria qué cambio no notan las pruebas con un fake model, y por qué.

> **Fuente:** qué cambios piden volver a probar, que se conserve la versión probada y que se revisen los cambios en las pruebas, adaptado de «Secure Agent Testing & Adversarial Validation», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), en inglés. Cambios: traducción, recorte y palabras propias. La tabla y el caso son propios.
