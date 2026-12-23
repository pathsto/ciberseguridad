# Trazas en papel

**Ayuda permitida: sin ayuda** para escribir y seguir los programas: papel, lápiz y la tabla de instrucciones de la clase. En el tramo 2, **documentación**: el material de MIT 6.004 y un diccionario de inglés. El [simulador de la LMC](https://peterhigginson.co.uk/lmc/) es gratis y no pide cuenta. Usalo solo para comprobar, después de anotar qué esperás. Todos los casos son ficticios.

**Cómo se arma una traza.** Una fila por instrucción ejecutada, con estas columnas: PC al empezar, instrucción, qué hace, ACC después, memoria que cambia, salida y PC al terminar. No corrijas sobre la marcha: si algo no da lo que esperabas, anotá en qué fila apareció la primera diferencia.

**Antes de comprobar** escribí qué salida esperás y cuántas instrucciones va a ejecutar la CPU. **Después** compará y explicá la diferencia. Cerrá cada tramo con una cosa que tu evidencia demuestra y una que no.

## 1. La cuenta regresiva (35 min)

Este programa pide un número y cuenta hacia atrás hasta cero. Está escrito con nombres y etiquetas: LOOP, QUIT y ONE son nombres de buzones.

```text
     INP
     OUT
LOOP BRZ QUIT
     SUB ONE
     OUT
     BRA LOOP
QUIT HLT
ONE  DAT 1
```

`DAT 1` no es una instrucción: reserva un buzón y guarda en él el número 1.

1. Ubicá el programa en los buzones desde el 00, una línea por buzón, y escribí el contenido numérico de cada uno. Las etiquetas se reemplazan por el número del buzón que nombran.
2. Con la entrada 3, anotá qué salidas esperás y cuántas instrucciones va a ejecutar la CPU. Después hacé la traza completa.
3. Sin hacer más trazas, escribí una fórmula para la cantidad de instrucciones que ejecuta la CPU con una entrada $n$, para $n$ de 0 en adelante. Justificala contando qué instrucciones se repiten en cada vuelta y cuáles se ejecutan una sola vez.
4. Comprobá la fórmula con la traza de $n = 0$ y la de $n = 1$.
5. Si tenés el simulador, cargá el programa y correlo con 3. Antes, anotá qué esperás ver en la salida.

**Para retomar:** dejá juntos la tabla de buzones, las tres trazas y la fórmula con su justificación.

> **Fuente:** el programa es el ejemplo de cuenta regresiva de [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: comentarios quitados; consignas y fórmula propias.

## 2. Los operandos de otra CPU (30 min)

La computadora del hombrecito es un modelo. El curso [Computation Structures (MIT 6.004)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) diseña una CPU llamada Beta, con 32 registros en lugar de un solo acumulador. Vas a buscar cómo arma la dirección de un dato.

**Antes de abrir el material**, escribí qué esperás: en la LMC la dirección está entera en la instrucción. ¿De dónde creés que sale en una CPU con muchos registros?

1. Abrí las [diapositivas anotadas de la unidad 9](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/), en inglés. Buscá las diapositivas «Beta Load and Store Instructions» y «Using LD and ST», y el texto que las acompaña.
2. Copiá la instrucción LD y la instrucción ST del ejemplo de «Using LD and ST». Para cada una, marcá qué partes se usan para calcular la dirección de memoria, de dónde sale el dato y adónde va.
3. Armá un cuadro con dos filas, LMC y Beta, y tres columnas: de dónde sale la dirección, adónde va el dato que se carga y de dónde sale el dato que se guarda.
4. Buscá en «Should We Support Constant Operands?» y en la diapositiva que sigue qué es un operando constante. Escribí cómo harías «sumá 1 al acumulador» en la LMC, que no los tiene, y explicá qué buzón agregás.

**Para retomar:** guardá el cuadro y anotá qué parte de tu predicción se confirmó.

## 3. Tu programa (45 min)

Escribí un programa para la LMC que pida tres números y muestre su suma.

1. Escribilo en códigos numéricos, buzón por buzón. Marcá cuáles buzones son instrucciones y cuáles son datos.
2. Mostrá que el contador de programa nunca llega a un buzón de datos: señalá dónde está HLT y dónde quedan los datos.
3. Elegí tres entradas que distingan tu programa de uno equivocado que suma solo los dos últimos números. Anotá la salida esperada y hacé la traza.
4. Si tenés el simulador, anotá qué esperás y correlo con las mismas entradas. Si la salida no coincide, buscá la primera fila de tu traza donde difiere.

**Para retomar:** guardá el programa, la traza y la razón por la que elegiste esas entradas.

## 4. El programa de la cantina (50 min)

La cantina del club tiene este programa para cobrar con recargo. Quien lo escribió dejó comentarios para cada buzón.

| Buzón | Contenido | Comentario de quien lo escribió |
| --- | --- | --- |
| 00 | 901 | Pide el precio |
| 01 | 106 | Le suma el recargo |
| 02 | 902 | Muestra el total |
| 03 | 105 | Precio de lista: 105 |
| 04 | 902 | Código de sucursal: 902 |
| 05 | 000 | Descuento: 0 |
| 06 | 015 | Recargo: 15 |

La encargada probó con un precio de 20, vio aparecer 35 y dijo: «Anda bien, lo dejamos así». Después piensan cambiar el precio de lista a 520.

Decidí si firmarías el programa como terminado. Entregá tu decisión con la evidencia que la sostiene y la versión que sí firmarías, con su prueba.

**Para retomar:** guardá tu decisión, las trazas y la versión corregida antes de abrir la solución.
