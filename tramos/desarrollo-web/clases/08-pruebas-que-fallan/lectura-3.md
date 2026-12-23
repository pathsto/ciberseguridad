# Probar la prueba

## Romper a propósito

Una prueba que siempre pasó puede ser muy buena o no mirar nada. Desde afuera se ven iguales. Hay una manera de distinguirlas: **romper a propósito lo que cuida y ver si avisa**.

Se hace en orden:

1. Con el código sin tocar, todas pasan.
2. En **una copia**, un solo cambio.
3. **Antes de correr**, anotás qué prueba esperás que falle.
4. Corrés, comparás y tirás la copia.

Con un cambio por vez, si algo falla sabés cuál fue. Con dos juntos, no.

## Qué se aprende de cada resultado

Volvamos a la panadería, con sus dos pruebas: una docena y cinco docenas.

| Cambio en `precio.py` | Qué pasa | Qué quiere decir |
| --- | --- | --- |
| Borrar el descuento | Falla `test_descuento` | Esa regla está cuidada |
| `>= 3` pasa a ser `> 3` | **Pasan las dos** | Nadie mira qué pasa con tres docenas |
| `total` pasa a llamarse `importe` en toda la función | Pasan las dos | Está bien: el precio es el mismo |

La segunda fila y la tercera dan el mismo `OK`, y significan lo contrario. En la segunda, un cliente que lleva tres docenas paga 2700 en lugar de 2430: algo cambió para alguien, y falta una prueba. En la tercera no cambió nada para nadie.

Por eso el resultado no se puede leer solo. Primero hay que contestar otra pregunta, mirando el cambio: **¿algo de lo prometido es distinto ahora para quien usa el programa?**

- Si es distinto y nada falla, hay un comportamiento **sin mirar**. Se escribe la prueba que falta y se comprueba que pasa con el código bueno y falla con el cambio.
- Si no es distinto y algo falla, la prueba está atada a **cómo está escrito** el código. Va a molestar cada vez que alguien lo ordene, y a la larga nadie le va a creer.

La guía de Google para revisar cambios hace esa misma pregunta: si las pruebas van a fallar de verdad cuando el código se rompa. También recuerda que las pruebas no se prueban solas y que rara vez se escriben pruebas para ellas, así que alguien tiene que asegurarse de que sirven.

## Por dónde se mira

Una prueba depende menos de cómo está escrito el código si usa la aplicación como la usaría otra persona: hace un pedido, mira la respuesta y mira lo guardado. Si en cambio busca una función interna por su nombre, falla el día que alguien le ponga un nombre mejor.

No es una regla para siempre. Una función con muchas reglas, como `precio`, se prueba directamente, y ahí su nombre es parte de lo prometido: otros programas la llaman así.

## Lo que sigue sin saberse

Que las pruebas avisen con cinco cambios dice que avisan con **esos cinco**. Podría haber un sexto que se escape. Tampoco dicen si la regla era la correcta: si la panadería quería el descuento desde cuatro docenas, las pruebas cuidan muy bien una regla equivocada.

## Para decidir sin ayuda

Caso ficticio. Un club anota gente en sus actividades. Una prueba manda un formulario con la edad vacía y espera un 422. Alguien cambia la regla «hay que tener 18 años o más» por «hay que tener 16 o más», y todas las pruebas pasan.

Antes del chequeo escribí si ese `OK` tranquiliza, qué te falta saber para decidirlo y qué prueba escribirías en cada caso. La lectura no lo resuelve.

## Para llevarte

- `OK` habla de lo que las pruebas miran, no de toda la aplicación.
- Un envío se mira en dos lugares: lo que contestó y lo que quedó guardado.
- Cada prueba arma su base y no depende de otra. La base de trabajo no se toca.
- Una prueba demuestra que sirve cuando falla con un cambio que rompe algo y pasa con uno que no.

> **Fuente:** la pregunta sobre si las pruebas fallan cuando el código se rompe, adaptado de «Tests», en [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), de Google, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es); cambios: traducción, resumen y ejemplos propios. Los tres cambios de la tabla se corrieron en la prueba del laboratorio.
