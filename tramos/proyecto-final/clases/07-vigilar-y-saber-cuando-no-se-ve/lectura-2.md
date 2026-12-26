# Un silencio, dos explicaciones

## No pasó, o no se ve

Una regla callada puede querer decir dos cosas: no hubo nada, o hubo y no quedó escrito. En la lista de avisos se ven iguales. Para separarlas hay que mirar si la fuente estaba anotando.

Hay tres formas de que falte algo, y cada una se descubre de otra manera:

| Qué falta | Cómo se nota |
| --- | --- |
| Horas enteras de una fuente | Con una **señal**: un renglón que la fuente escribe cada hora, aunque no pase nada |
| Un renglón que llegó roto | Contándolo: leídos más rechazados tienen que dar el total |
| Algo que ninguna fuente anota | No se nota mirando los registros. Hay que preguntarse qué hace el sistema y buscar dónde queda |

**La cobertura** (*coverage*) reúne las tres: qué horas se pudieron mirar, qué se rechazó y qué no mira nadie. Va siempre al lado de la lista de avisos.

## Una mitad resuelta

Caso ficticio. Seguimos en la biblioteca de herramientas. Este es un pedazo del registro de su web:

| Hora | ¿Hay señal? | Pedidos |
| --- | --- | --- |
| 13 | Sí | 4 |
| 14 | Sí | 0 |
| 15 | No | 0 |
| 16 | Sí | 3 |

Las 14 y las 15 tienen cero pedidos y no dicen lo mismo:

- **De las 14** se puede decir que la web no anotó ningún pedido mientras estaba anotando.
- **De las 15** no se puede decir nada. Una regla que mira la web no tuvo qué mirar.

El router del edificio lleva su propio registro, en otro equipo, y ahí la señal está completa. De las 15 dice: veintidós conexiones a la web, desde una misma dirección.

**Completá la razón que falta.** El router es un **observador independiente** (*independent observer*): vio lo mismo desde otro lugar, y lo que rompió el registro de la web no lo tocó. Con él se puede afirmar que a las 15 la web tuvo actividad. No se puede afirmar qué herramientas miró esa persona, porque… Escribí el final de la frase antes de pasar al chequeo.

## Hasta dónde llega cada comprobación

**La señal** dice que la fuente podía escribir a esa hora. No garantiza que haya escrito todo. Un programa puede mandar su señal y perder justo el renglón que te importa.

**Un evento de prueba** que aparece en el registro muestra que ese evento se guardó. De los otros no dice nada.

**Comparar con una lista de lo esperado** llega más lejos: si alguien independiente sabe que hubo diez pedidos y el registro tiene nueve, falta uno. Para eso hay que fijar el período antes de comparar. Y la lista no puede venir de quien escribió el registro: si se olvidó un pedido en un lado, lo va a olvidar también en el otro.

**Un hueco** no demuestra que alguien haya borrado algo. Se llenó el disco, se cortó la luz o se apagó el programa. Que falte es un hecho, y el motivo se investiga aparte.

## Lo que se rechaza también es un dato

Un lector de registros encuentra un renglón cortado. Lo que falta parece obvio y dan ganas de completarlo. Si lo completás, nadie va a poder separar lo que decía el registro de lo que supusiste.

Se rechaza, se cuenta y se guarda con su motivo. Después las reglas lo consultan: si la traza que buscás está en un renglón rechazado, la respuesta es `no se sabe`, aunque la señal de esa hora esté.

> **Fuente:** el observador independiente, el período fijado de antemano, lo que muestra un evento de prueba y no tomar una falta como prueba salen de la pregunta 4 y de «Don’ts», en [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción propia y ejemplo. La señal por hora y los renglones rechazados son de esta clase.
