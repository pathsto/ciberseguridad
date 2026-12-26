# Sacarla y ver qué falla

Para comparar con tu tabla: sin el contrato, `prestar("L-3", 90)` sigue dando 0 préstamos, porque lo frena el permiso. No sirve. Un guion que sí: `prestar("L-8", 90)`, con 0 préstamos con la protección y 1 sin ella.

## Probar la prueba

Una prueba en verde puede querer decir dos cosas: que el programa anda, o que la prueba no mira donde tiene que mirar. Desde afuera se ven igual. Para distinguirlas, se rompe el programa a propósito:

1. **Predecí** qué prueba va a fallar.
2. **Sacá** una sola protección.
3. **Corré** todas las pruebas y compará.
4. **Devolvé** la protección y corré otra vez: tienen que volver a pasar todas.

| Qué ves al sacarla | Qué quiere decir |
| --- | --- |
| Falla la prueba que dijiste | La protección está probada, para ese pedido |
| No falla ninguna | Nadie la estaba probando. Se corrige la prueba |
| Falla otra | Mirá el guion de las dos: alguna prueba algo distinto de lo que dice su nombre |
| Fallan varias | Puede estar bien: más de un guion pasaba por ahí. Tenés que poder explicar cada una |

Se sacan de a una. Si sacás dos y algo falla, no sabés por cuál.

## Fallar, cortarse, colgarse

- **Falla** (`FAIL`): la comparación dio distinto. Es lo que buscás: muestra qué quedó en la base y qué se esperaba.
- **Se corta** (`ERROR`): el programa se rompió antes de llegar a comparar. Por ejemplo, sin el contrato, un pedido al que le falta un argumento llega hasta la función, y Python se queja. También es un rojo y también avisa, pero dice menos.
- **Queda colgada:** no termina nunca. Es lo peor, porque no hay resultado, y las que venían después no corren.

Lo último pasa con el **tope**. Un fake model que siempre pide algo más parece ideal para probarlo. Con el tope, la corrida se corta. Sin el tope, no para jamás. El guion tiene que ser **más largo que el tope, y tener fin**. Con un tope de 3, cinco turnos distintos y una respuesta final:

| | Turnos en la agenda |
| --- | --- |
| Con el tope | 3 |
| Sin el tope | 5, y la prueba falla |

Los cinco son distintos por otra razón: si fueran iguales, cortaría antes la repetición.

## Lo que no dicen

Cuando cada protección tiene su prueba, sabés qué pasa **si el modelo pide mal**, con los pedidos que escribiste. Quedan afuera:

- **Si el modelo va a pedir bien.** Para eso hacen falta corridas con el modelo puesto.
- **Los pedidos que no escribiste.** Una protección puede estar y tener un hueco. Sacarla entera no lo muestra; cambiarle una parte, a veces sí.
- **Lo que no deja rastro donde mirás.** Leer un dato ajeno no agrega ninguna fila.
- **Si el límite está bien elegido.** La prueba dice que corta en 3, no que 3 sea lo que conviene.

Y hace falta una prueba del otro lado, la de un trabajo permitido que se hace. Un programa que rechaza todo pasa todas las pruebas que esperan que no quede nada.

## Para decidir

Caso ficticio. El agente de una radio barrial programa canciones con `programar(cancion, hora)`. El programa lo corta después de llamar al modelo 4 veces. Escribí el guion de la prueba del tope: cuántos pedidos, iguales o distintos, y cómo termina. Decí cuántas canciones quedan con el tope y cuántas sin él.

## Para llevarte

- El programa se prueba con un guion y da siempre lo mismo. El modelo se mide aparte, con muchas corridas.
- El guion tiene que ser tal que solo la protección que probás pueda frenarlo, y que se note si nadie lo hace.
- Se mira cómo quedó la base. Las frases las escribió el guion.
- Una prueba que nunca viste fallar todavía no mostró nada.

> **Fuente:** la diferencia entre una prueba que falla y una que se corta por otro error, de «Organización del código de pruebas» en la [documentación de unittest](https://docs.python.org/es/3/library/unittest.html), de Python Software Foundation. Solo enlace. Los pasos, las tablas y los casos son propios.
