# Repartir tiene un costo

## Dos recuerdos

En un agente, el modelo escribe qué herramienta (*tool*, una función del programa) quiere usar, y el programa que lo rodea la ejecuta. Antes, el programa decide si ese pedido entra en el **permiso** de la tarea, que armó con lo que la persona eligió. El modelo no puede agrandar ese permiso.

Para saber si el trabajo quedó hecho no se lee el mensaje final. Se compara **cómo quedó la base** con cómo tenía que quedar.

## Tres armados

Caso ficticio, el de toda la clase. La mesa de ayuda de una cooperativa recibe un pedido: «Limpiá E-3 después de las 18, que hasta esa hora atienden». Hay que buscar el equipo, crear la tarea y avisarle a su área. Se puede armar de tres maneras:

| Armado | Quién hace qué |
| --- | --- |
| Uno solo | Un agente busca, crea la tarea y avisa |
| Un coordinador que reparte | Uno lee el pedido y busca el equipo. Le encarga lo demás a un ayudante, que crea y avisa |
| Uno que hace y otro que revisa | Uno hace todo. Otro mira el trabajo y lo aprueba o no |

Los dos últimos parecen más serios: se parecen a un equipo de personas. Pero cada agente que se suma trae dos cosas:

- **Más llamadas al modelo.** Cada agente necesita las suyas, y cada llamada cuesta y tarda.
- **Un pase.** Lo que sabe un agente no lo sabe el otro. El segundo ve solo lo que le escriben, y ahí se puede perder un dato.

Además, el pase puede fallar aunque los dos agentes trabajen bien por separado.

## Cuándo puede valer la pena

Anthropic, una empresa que hace modelos, contó cómo armó un sistema de varios agentes para investigar temas. Les sirvió cuando había muchas búsquedas que no dependían una de otra, o más información de la que entra en la ventana de contexto de un solo modelo, el texto que puede tener en cuenta en una llamada. También contaron la otra cara: en sus datos gastaba mucho más, y encajaba mal cuando todos necesitaban lo mismo o cuando cada parte dependía de las demás. Es la experiencia de una empresa con su sistema, no una ley.

De ahí salen tres preguntas para antes de repartir:

1. **¿Las partes son independientes?** Si una necesita lo que averiguó la otra, va a haber un pase.
2. **¿Hay algo que uno solo no puede?** Por ejemplo, no le entra toda la información.
3. **¿Mejora el resultado con los mismos casos?** Esto no se contesta pensando. Se corre.

## Un caso resuelto

Los seis pedidos de la mesa de ayuda, contra las tres preguntas:

1. **Independientes: no.** Crear la tarea necesita la hora que leyó quien recibió el pedido, y avisar necesita el área que encontró quien buscó.
2. **Algo que uno no puede: no.** Son tres herramientas y un pedido de una línea.
3. **Mejora: no se sabe todavía.** Hay que correr los mismos seis casos con los tres armados y comparar cómo queda la base.

Con dos «no», se empieza por uno solo, y los otros tienen que ganarse el lugar con casos. No es lo mismo que decir «varios agentes no sirven»: con otras respuestas, la decisión cambia.

Antes del chequeo, tapá la página y decí de memoria las dos cosas que trae cada agente que se suma.

> **Fuente:** cuándo sirvió repartir, cuándo no y que gasta más resumen «Benefits of a multi-agent system», de [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), de Anthropic, en inglés. Sin licencia abierta: solo enlace y paráfrasis. Las tres preguntas, la tabla y el caso son propios.
