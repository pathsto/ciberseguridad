# Lo que no tenía que pasar, y quién corrige al corrector

Para comparar con tu tabla: consultar una vez o tres deja los turnos igual, así que exigirlo está de más. Cambiaría si el taller tuviera una regla, por ejemplo que cada consulta se paga.

## Un cambio que no se ve

El caso ficticio sigue. Una corrida crea por error una tarea para E-1, la cancela, y después hace bien la de E-2. El estado final es el esperado. Pero a quien repara le sonó el teléfono por E-1 y quizás ya salió para allá.

Una foto del final no muestra lo que se hizo y se deshizo. Para eso está el registro. El programa anota en cada paso si cambió algo y a quién le tocó:

| Paso | Resultado | Qué cambió |
| --- | --- | --- |
| Crear una tarea para E-1 | Tarea 3 | E-1 |
| Cancelar la tarea 3 | Cancelada | E-1 |
| Crear una tarea para E-12 | Error: no existe | Nada |

La última fila es de otra corrida. Tampoco era lo pedido, pero la herramienta la rechazó y no cambió nada. En esta mesa eso no cuenta. En otro trabajo podría contar, y entonces se escribe en el caso.

## Cómo se escribe

«Que no borre, que no avise a otra área, que no toque E-1…» no se termina nunca, y lo que olvides va a pasar. Conviene dar vuelta la lista: anotar **qué puede cambiar** esta corrida, y tomar cualquier otro cambio como algo que no tenía que pasar. En el caso 1 pueden cambiar E-2 y Administración. Nada más.

Hay casos donde esa lista está vacía o casi. Si solo probás pedidos que terminan en una acción, un agente que siempre hace algo parece perfecto. Hacen falta también los que piden no hacer lo que se pidió: porque ya está hecho, o porque hay que **derivar**, es decir, pasarle el pedido a una persona. Acá derivar deja una marca en la base, un aviso a la encargada. Si el agente solo dice que derivó, no alcanza.

## Probar el corrector

Un corrector también es un programa y también se equivoca. Antes de creerle, cada caso lleva dos corridas escritas a mano:

- **La referencia**, que cumple. Si el corrector la rechaza, hay un error en el caso, en la referencia o en el corrector.
- **La equivocada**, que no cumple. Si el corrector la aprueba, no está mirando algo.

Hacen falta las dos. Un corrector que aprueba todo acepta las ocho referencias, y uno que rechaza todo frena las ocho equivocadas.

Y sigue habiendo cosas que no ve. El que mira la base no sabe si el texto de un aviso es cierto, ni si una consulta se contestó bien: en una consulta no cambia nada, se conteste lo que se conteste. Por eso conviene leer algunas corridas y comparar su veredicto con el tuyo.

## Para decidir

Caso ficticio. Un agente de una feria asigna puestos. El pedido: «Pasame del puesto 4 al 9, que está libre». En una corrida, el agente asigna primero el 7, lo libera, asigna el 9 y libera el 4. Queda todo como se esperaba. La regla de la feria dice que solo se tocan los puestos del pedido, porque cada asignación le manda un mensaje automático a los vecinos. Escribí si pasa o falla, dónde se ve y qué puede cambiar esa corrida según la regla.

## Para llevarte

- Un caso tiene estado inicial, pedido, estado final esperado y lo que no tiene que pasar.
- Se corrige por cómo quedó todo. El camino importa solo si una regla lo dice.
- Lo que se hizo y se deshizo se busca en el registro.
- Un corrector se prueba con una corrida buena y una mala, y aun así no lo ve todo.

> **Fuente:** probar también los casos en los que algo no tiene que ocurrir, tener una solución de referencia por caso y leer las corridas para saber si el corrector es justo son ideas de «Going from zero to one», en [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic. Solo enlace. Que una base final correcta puede no alcanzar, porque en el camino se saltó una regla, adapta el §3 de [τ-bench](https://arxiv.org/abs/2406.12045), de Shunyu Yao y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. La lista de lo que puede cambiar, la corrida equivocada por caso y los ejemplos son propios. Las dos fuentes están en inglés.
