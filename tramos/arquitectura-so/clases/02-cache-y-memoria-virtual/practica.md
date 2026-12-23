# El recorrido de un dato

**Ayuda permitida: sin ayuda** en los tramos 1, 3 y 4: papel, lápiz y las reglas de la clase. En el tramo 2, **documentación**: las diapositivas anotadas de MIT 6.004 y un diccionario de inglés. Todo es gratis y no pide cuenta. Todos los casos son ficticios.

**Antes de comprobar** escribí qué esperás: cuántos hits, qué dirección física, qué excepción. **Después** compará y explicá la diferencia. Cerrá cada tramo con una cosa que tu evidencia demuestra y una que no.

Las reglas son las de la clase: la caché tiene 10 líneas, cada dirección va a la línea de su última cifra, y la etiqueta es lo que queda adelante. Una escritura cuenta como un acceso, igual que una lectura. En la memoria virtual, las páginas son de 10, la primera cifra de una dirección virtual es la página y la física es $\text{frame} \times 10 + \text{offset}$.

## 1. Una vuelta que se repite (40 min)

Es la cuenta regresiva de la clase anterior, ya ubicada en los buzones. Por ahora no hay memoria virtual: las direcciones van directo a la caché, que empieza vacía.

| Buzón | Contenido | Nombre |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 902 | OUT |
| 02 | 706 | BRZ 06 |
| 03 | 207 | SUB 07 |
| 04 | 902 | OUT |
| 05 | 602 | BRA 02 |
| 06 | 000 | HLT |
| 07 | 001 | dato: 1 |

1. Con la entrada 3, la CPU ejecuta 16 instrucciones, como mostró la traza de la clase anterior. Antes de seguir, anotá cuántos accesos a la memoria esperás en total y cuántos hits.
2. Hacé la traza de accesos con las columnas del caso resuelto de la primera lectura: número, acceso, buzón, línea, qué había en la línea y resultado.
3. Sin hacer más trazas, escribí una fórmula para la cantidad de accesos y otra para la de hits con una entrada $n$, para $n$ de 1 en adelante. Justificalas: ¿qué accesos se repiten en cada vuelta? ¿Cuántos buzones distintos se tocan? Comprobalas con $n = 1$.
4. Con una caché de 4 ciclos y una memoria de 100, calculá el tiempo medio de acceso para $n = 3$ y para $n = 100$.
5. Alguien ordenó el programa y movió el dato 1 al buzón 13. La instrucción del 03 ahora es 213 (SUB 13) y el 07 quedó sin usar. Todo lo demás es igual. Antes de seguirla, anotá cuántos hits esperás con la entrada 3. Después hacé la traza.
6. Escribí la fórmula de misses de esta versión para $n$ de 1 en adelante y calculá el tiempo medio para $n = 100$. ¿Cuántas veces más lento es el acceso promedio que en la versión original?
7. Decidí en qué buzones podría ir el dato sin agregar misses y en cuáles no. Justificalo con las líneas que usa la vuelta.

**Para retomar:** dejá juntas las dos trazas, las fórmulas y la lista de buzones buenos y malos para el dato.

## 2. Caché y memoria virtual en otra fuente (35 min)

Las unidades 14 y 16 del curso [Computation Structures (MIT 6.004)](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/) tratan, en inglés, la caché y la memoria virtual, con el mismo razonamiento de la clase pero con cachés y páginas reales.

**Antes de abrir el material**, escribí dos cosas en las que creés que se parecen la caché y la memoria principal cuando guarda páginas del disco, y una en la que creés que se diferencian.

1. Abrí las [diapositivas anotadas de la unidad 14](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/). En «Example: How High of a Hit Ratio?», buscá qué porcentaje de hits hace falta para que el tiempo medio sea de 5 ciclos, con 4 y 100 ciclos. Antes de leer la respuesta, calculalo con la fórmula de la clase. Anotá también qué porcentaje de hits midieron en programas reales y con qué benchmark (conjunto de pruebas).
2. En «Direct-Mapped Cache Problem: Conflict Misses», buscá cuánto baja el porcentaje de hits en el ejemplo y por qué. Relacionalo con la versión del dato en el 13 del tramo 1.
3. Abrí las [diapositivas anotadas de la unidad 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/). En «Extending the Memory Hierarchy (continued)» e «Impact of Enormous Miss Penalty», buscá cuánto más lento es el disco que la DRAM y qué tres decisiones de diseño saca el texto de esa diferencia. Buscá también quién atiende un miss: el hardware o el software.
4. Armá un cuadro con dos filas, caché y memoria virtual, y cinco columnas: qué se copia, dónde puede quedar la copia, quién resuelve un miss, cuánto cuesta un miss y cuándo se escribe en el nivel de abajo lo que cambió.
5. En «Page Map Arithmetic» y su ejemplo, rehacé vos las cuentas para direcciones virtuales de 32 bits, físicas de 30 bits y páginas de 4 KB: cuántas páginas virtuales hay, cuántos frames físicos y cuántas entradas tiene la tabla de páginas.

**Para retomar:** guardá el cuadro, las cuentas y qué parte de tu predicción se confirmó.

## 3. Los accesos de dos programas (40 min)

Dos programas, P y Q, corren en la misma computadora. Estas son sus tablas de páginas. L es leer, E es escribir y X es ejecutar.

| Página | Tabla de P | Tabla de Q |
| --- | --- | --- |
| 0 | frame 04, L X | frame 21, L X |
| 1 | frame 17, L E | frame 11, L E |
| 2 | en el disco, L E | sin asignar |
| 3 | frame 09, L X | frame 09, L X |
| 4 | sin asignar | sin asignar |
| 5 | sin asignar | frame 17, L E |
| 6 a 9 | sin asignar | sin asignar |

Si hace falta traer una página del disco, el sistema operativo usa el frame 28, que está libre, y la página conserva sus permisos.

1. Antes de traducir, marcá cuáles de estos accesos creés que van a terminar en una excepción y de qué tipo: page fault, permiso o página sin asignar.
2. Para cada acceso, anotá la página, el permiso que hace falta y la dirección física, o la excepción. Si hay un page fault, anotá cómo queda la tabla y la dirección física cuando se repite la instrucción.

| # | Programa | Acceso | Dirección virtual |
| --- | --- | --- | --- |
| 1 | P | buscar instrucción | 03 |
| 2 | P | leer | 15 |
| 3 | P | escribir | 15 |
| 4 | P | escribir | 07 |
| 5 | P | leer | 26 |
| 6 | Q | buscar instrucción | 03 |
| 7 | Q | leer | 15 |
| 8 | Q | buscar instrucción | 34 |
| 9 | Q | escribir | 34 |
| 10 | Q | buscar instrucción | 18 |
| 11 | Q | leer | 70 |

3. Compará los accesos 1 y 6, y los 2 y 7: misma dirección virtual, ¿misma física? Compará el 8 con el mismo acceso hecho por P.

**El informe de Q.** Quien instaló Q escribió: «P y Q están aislados: cada uno tiene su tabla de páginas, así que Q no puede leer ni cambiar los datos de P». Decidí si lo firmarías. Entregá tu decisión con la evidencia de las tablas, la corrección que harías y la prueba que muestra la diferencia.

**Para retomar:** guardá la tabla de traducciones y tu dictamen sobre el informe antes de abrir la solución.

## 4. Del programa a la caché, paso a paso (45 min)

Ahora juntamos todo. La CPU produce una dirección virtual; el TLB guarda traducciones recientes; si no la tiene, la MMU lee la tabla de páginas; la caché recibe la **dirección física**, y su línea es la última cifra de esa dirección. Si hay un miss en la caché, se lee la memoria principal; si la página no estaba, interviene el sistema operativo y el disco.

1. Dibujá el recorrido de un acceso con todas sus bifurcaciones: en el TLB hay un hit o un miss, la página está o no, el permiso alcanza o no, en la caché hay un hit o un miss. Al lado de cada paso, anotá quién lo resuelve: un circuito (TLB, MMU, caché) o el sistema operativo. Podés hacerlo en papel.
2. Usá las tablas del tramo 3. Al empezar, el TLB tiene lugar para varias traducciones, pero solo guarda la de la página 0 de P (frame 04) y la caché tiene en la línea 5 la copia de la física 175. P hace estos tres accesos, en orden: lee 15, lee 05 y vuelve a leer 15. Antes de seguirlos, anotá para cada uno qué esperás en el TLB, qué dirección física sale y si en la caché hay un hit.
3. Seguí los tres accesos en tu dibujo, caja por caja, y anotá cómo quedan el TLB y la línea 5 después de cada uno.
4. El tercer acceso tiene un resultado que quizás no esperabas. Explicá por qué pasa, usando lo que la traducción hace con el offset.
5. Escribí qué partes de este recorrido puede ver el programa P y cuáles no. Si P solo puede medir cuánto tarda cada acceso, ¿qué podría deducir, y qué no?

**Para retomar:** guardá el dibujo, la traza de los tres accesos y tu explicación del tercero.
