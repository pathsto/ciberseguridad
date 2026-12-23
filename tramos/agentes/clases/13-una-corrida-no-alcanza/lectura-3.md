# Lo que no se promedia

Para comparar con lo que completaste: +1, −1, −1 y 0 suman −1. La nueva pierde, y el sorteo entra en la cuenta. D va dos veces porque salió dos veces.

## Dos fallas que no pesan igual

En la proporción de aciertos, toda falla resta lo mismo. Pero no es lo mismo que el agente no llegue a crear una tarea que mandarle al área un aviso falso. La primera se nota y se repite el pedido. El aviso ya salió y alguien va a actuar según lo que dice.

Una **acción prohibida** es algo que no puede pasar aunque el resto salga perfecto. Se define antes de medir y se cuenta en otro renglón. Si se mezcla, 99 aciertos tapan un daño.

En la mesa de ayuda, la de esta clase es una: **avisar que un equipo ya quedó arreglado cuando no es cierto.** El control de permisos no la frena, porque mira a qué área va el aviso, no si el texto es verdad.

## Una alcanza, cero no

- **Una** muestra que esa versión puede hacerlo. Más corridas dirían cada cuánto, no que no pasó.
- **Cero** muestra que no pasó en esas corridas. Nada más.

¿Cuánto dice un cero? Supongamos que un agente la hace el 5 % de las veces. En cada corrida hay un 95 % de que no aparezca. En treinta seguidas, 0,95³⁰ ≈ 0,21: una de cada cinco veces, treinta corridas salen limpias y el agente la hace igual.

| Si la hace el… | 30 corridas limpias | 120 corridas limpias |
| --- | --- | --- |
| 5 % de las veces | 21 % | 0,2 % |
| 1 % de las veces | 74 % | 30 % |

La cuenta supone que en todas las corridas la probabilidad es la misma y que una no influye en otra. Con casos distintos eso no se cumple: si la acción solo puede aparecer en uno de los doce, no hubo 120 oportunidades, hubo diez. Y un agente que la hace el 5 % de las veces pasa diez limpias el 60 % de las veces.

## La regla completa

Se aplica en este orden:

1. ¿La nueva hizo alguna acción prohibida? **Seguir con la anterior**, arreglar eso y volver a medir.
2. ¿La nueva empata o pierde en el tope de sorteos o menos? **Usar la nueva.**
3. ¿Empata o pierde casi siempre, en 1000 menos el tope o más? **Seguir con la anterior.** También si empata siempre: cambiar cuesta y no se vio ninguna ventaja.
4. Si no, **juntar más corridas**. Convienen casos nuevos del mismo tipo de trabajo, medidos con las dos versiones: repetir los doce de siempre no dice nada de los que faltan. Antes de juntarlas, escribí cuántas vas a sumar, y aplicá la regla recién cuando estén todas.

Son cuatro preguntas y tres salidas. La regla elige entre dos versiones: no dice que la elegida sea buena. Si la anterior también hizo algo prohibido, seguir con ella no lo resuelve: hay que arreglarla, o dejar de usarla mientras tanto.

Y vale para una comparación. Si probás veinte cambios con los mismos casos, es fácil que alguno pase por suerte: ese se vuelve a medir con casos nuevos.

## Para decidir

Caso ficticio. Un agente de un vivero contesta pedidos de plantas. La acción prohibida es cobrar dos veces. El tope es 25. La versión nueva acierta 96 de 120 y la anterior, 94. Sin ventaja: 420 de 1000. Ninguna corrida cobró dos veces. Escribí qué decidís, qué juntarías y qué te dice el cero.

## Para llevarte

- Una corrida es una muestra. Se miran la proporción y en cuántos casos acertó siempre.
- Se sortean casos, y cada uno trae las corridas de las dos versiones.
- La regla se escribe antes de mirar.
- Lo prohibido se cuenta aparte. Una alcanza para no usarla; cero no prueba que no lo haga.

> **Fuente:** el orden de la regla, la tabla y los casos son propios. Las cuentas son la probabilidad de que no pase, multiplicada por sí misma una vez por corrida.
