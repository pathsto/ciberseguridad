# El mismo buzón, dos lecturas

## Un número no dice qué es

En la computadora del hombrecito, las instrucciones y los datos se guardan en la misma memoria y con el mismo formato: números de tres cifras. Es la idea del programa almacenado, que se conoce como [arquitectura de von Neumann](https://es.wikipedia.org/wiki/Arquitectura_de_von_Neumann): según el curso Computation Structures del MIT, casi todas las computadoras modernas se basan en ella.

Un buzón no trae una etiqueta que diga «dato» o «instrucción». Lo que decide es cómo llega la CPU a ese buzón:

- Si lo nombra una instrucción como LDA o ADD, la CPU lee su contenido como un **dato**.
- Si lo señala el contador de programa, la CPU busca su contenido como **instrucción** y la ejecuta, sea lo que sea.

Por eso quien programa tiene que cuidar que el contador de programa nunca llegue a un buzón con datos. Si llega, la máquina va a tratar ese número como una orden.

## Por qué importa en seguridad

Si un programa guarda lo que entra por la bandeja de entrada en un buzón al que después llega el contador de programa, ese número se ejecuta. Quien escribe la entrada elige, sin saberlo o a propósito, una instrucción que la CPU va a ejecutar. Hay software malicioso que busca justamente eso en computadoras reales: meter su propio código en la zona de datos de otro programa y lograr que se ejecute, por ejemplo con un [buffer overflow](https://es.wikipedia.org/wiki/Desbordamiento_de_b%C3%BAfer) (desbordamiento de búfer).

Para prevenirlo, muchas CPU pueden marcar zonas de la memoria como solo para datos, con el [bit NX](https://es.wikipedia.org/wiki/Bit_NX) (*No eXecute*, no ejecutar): lo que está ahí no se puede ejecutar como instrucción. Cómo lo usa el sistema operativo es tema de las clases siguientes del tramo.

## Para llevarte

- La CPU repite un ciclo: busca la instrucción que señala el contador de programa, le suma 1 al contador y la ejecuta. Un salto cambia el contador.
- En las instrucciones que usan un buzón, las dos últimas cifras indican su dirección. ADD, por ejemplo, suma el contenido de ese buzón.
- STA pisa lo que había en el buzón de destino; LDA no cambia el buzón de origen.
- Un número es dato o instrucción según cómo llega la CPU a él. Si el contador de programa llega a un dato, lo ejecuta.

## Una línea de más

Caso ficticio, adaptado de un ejemplo de Wikipedia. Al programa del club le agregaron un segundo OUT para mostrar el resultado dos veces. Lo insertaron antes de HLT, así que HLT pasó del buzón 07 al 08. Nadie corrigió las instrucciones que guardan los números: siguen escribiendo en los buzones 08 y 09.

| Buzón | Contenido | Nombre |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 308 | STA 08 |
| 02 | 901 | INP |
| 03 | 309 | STA 09 |
| 04 | 508 | LDA 08 |
| 05 | 209 | SUB 09 |
| 06 | 902 | OUT |
| 07 | 902 | OUT |
| 08 | 000 | HLT |
| 09 | 000 | (sin usar) |

La primera entrada es 600 y la segunda, 2. Antes de seguir, hacé la traza en papel con las columnas de la primera lectura. Pará cuando el contador de programa vuelva a un buzón por el que ya pasó o cuando la máquina se detenga. Anotá qué contiene el buzón 08 en el momento en que el contador de programa llega a él.

Decidilo solo, sin ayuda: el chequeo pregunta qué pasa.

> **Fuente:** el caso de la instrucción insertada y la entrada 600 se adaptó de la sección «Etiquetas» de [Little man computer](https://es.wikipedia.org/wiki/Little_man_computer), y la separación de código y datos sale de [Bit NX](https://es.wikipedia.org/wiki/Bit_NX), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que casi todas las computadoras modernas usan el programa almacenado lo dicen las [diapositivas anotadas de la unidad 9](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/) de Computation Structures, de Chris Terman, MIT OpenCourseWare, que solo se enlazan ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)). Cambios: recorte, la instrucción insertada es un segundo OUT, la segunda entrada y la consigna de traza son propias.
