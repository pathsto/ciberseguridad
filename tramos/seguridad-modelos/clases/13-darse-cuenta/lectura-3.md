# Lo que las entradas no pueden mostrar

## La semana en la que no sonó nada

En la semana 15, la empresa de mudanzas (caso ficticio) midió 0,06 en las palabras y 0,03 en los camiones. Todo tranquilo. Esa semana, varias familias esperaron con el piano en la vereda un camión donde no entraba.

La empresa había cambiado una regla: los pianos van en el grande. Los pedidos eran los de siempre. El modelo contestó lo de siempre. Lo que cambió es cuál era la respuesta correcta.

Cambiar el umbral no ayuda. Si los pedidos son iguales y solo cambia la respuesta correcta, **no hay ninguna cuenta sobre los pedidos que pueda verlo**: el dato que falta no está ahí.

## Casos con la respuesta conocida

Lo que falta es una **muestra etiquetada**: algunos pedidos de la semana con la respuesta correcta anotada por una persona. Es el dato caro. El NIST recoge esa dificultad: con el modelo ya en uso, esas etiquetas suelen llegar tarde, costar mucho o no existir.

Para que sirva:

- **Se sortea.** Si solo se revisan los pedidos con queja, no se sabe qué pasó con los demás, y la tasa sale inflada.
- **Se etiqueta sin ver la respuesta del modelo**, para no copiarla.
- **Se etiqueta con la regla de hoy.** Quien use la regla vieja va a decir que todo está bien.

La empresa sortea 50 por semana y anotó antes su umbral: 7 fallas. En la semana 15 hubo 12: un 24 %, con un intervalo de 14,3 % a 37,4 %. De esas 12, 10 eran pianos.

## Qué se hace

| Paso | Cuándo ayuda |
| --- | --- |
| **Revisar** | Primero, salvo que el daño no pueda esperar: leer las fallas y buscar qué tienen en común |
| **Volver** a la versión anterior | Si la anterior acierta con **esos mismos** casos |
| **Apagar**, en todo o en una parte | Si ninguna versión sirve: decide una persona, por lo menos en los casos que fallan |

La empresa probó la versión anterior con los mismos 50 pedidos: falló en 13. También había aprendido la regla vieja. Volver no arreglaba nada.

Lo que hizo fue apartar cada pedido que nombra un piano, para que una persona elija el camión, y juntar ejemplos con la regla nueva para entrenar otra vez. Con los pedidos viejos no alcanza: enseñan la respuesta de antes.

Y agregó un renglón a su procedimiento: **quien cambia una regla le avisa a quien mantiene el modelo**. Es más barato que descubrirlo por las fallas.

## Qué no hace falta guardar

Vigilar pide datos, y es fácil guardar todo «por si acaso». Mirá qué usa cada medida:

- **La distancia** usa cuántas veces está cada palabra en la semana. No usa el pedido entero, ni el nombre, ni el teléfono. Con las palabras raras juntas en «otras», tampoco queda el apellido que alguien escribió en el mensaje.
- **La muestra** usa el texto de 50 pedidos, hasta etiquetarlos y entender las fallas. Después alcanza con la respuesta correcta y la que dio el modelo.

La empresa necesita el teléfono para hacer la mudanza. Eso no lo vuelve necesario para vigilar el modelo.

## Ahora decidí vos

Sin ayuda. La empresa puso una versión nueva, la 3. En su primera semana:

- las palabras dan 0,08, con el umbral en 0,15;
- la 3 falla en 11 de 50 pedidos sorteados, con el umbral en 7;
- la 2, con esos mismos 50, falla en 3.

Alguien escribe: «Las palabras no avisaron: el modelo está bien. Lo de las 11 fue mala suerte». Anotá qué contestás, qué hacés hoy y qué mirarías después. Lo vas a comparar en el chequeo.

## Para llevarte

- Un modelo que nadie tocó puede empeorar: cambió lo que recibe, o cambió cuál es la respuesta correcta.
- Comparar palabras y categorías con una línea de base es barato. Avisa que algo cambió, no que el modelo falla.
- El umbral se elige con las primeras semanas y se anota antes de mirar las últimas.
- Que las entradas parezcan iguales no prueba que todo ande bien. Para eso hace falta una muestra sorteada con la respuesta conocida.
- Antes de volver atrás, se prueba la versión anterior con los mismos casos.

> **Fuentes:** que ningún método que mire solo las entradas puede ver un cambio que está solo en las respuestas está en §3.6.1 de [Dive into Deep Learning](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html), de Aston Zhang y otros, y que hacen falta ejemplos nuevos etiquetados, porque los viejos enseñan la regla vieja, en §3.6.4. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen sin fórmulas y ejemplos propios. La falta de respuestas conocidas está en §3.2.1 de [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Solo enlace; contado con palabras propias. El caso, los números y los pasos son propios.
