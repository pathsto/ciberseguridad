# Una resolución de referencia

Compará con lo que escribiste. Si llegaste a otra fórmula u otro dibujo y tu traza los sostiene, también valen.

## 1. Una vuelta que se repite

Con la entrada 3 hay 19 accesos: las 16 búsquedas de instrucción y 3 lecturas del dato, una por cada SUB. H es hit y M, miss.

| # | Acceso | Buzón | Línea | Resultado |
| --- | --- | --- | --- | --- |
| 1 | buscar INP | 00 | 0 | M |
| 2 | buscar OUT | 01 | 1 | M |
| 3 | buscar BRZ | 02 | 2 | M |
| 4 | buscar SUB | 03 | 3 | M |
| 5 | leer el dato | 07 | 7 | M |
| 6 | buscar OUT | 04 | 4 | M |
| 7 | buscar BRA | 05 | 5 | M |
| 8 | buscar BRZ | 02 | 2 | H |
| 9 | buscar SUB | 03 | 3 | H |
| 10 | leer el dato | 07 | 7 | H |
| 11 | buscar OUT | 04 | 4 | H |
| 12 | buscar BRA | 05 | 5 | H |
| 13 | buscar BRZ | 02 | 2 | H |
| 14 | buscar SUB | 03 | 3 | H |
| 15 | leer el dato | 07 | 7 | H |
| 16 | buscar OUT | 04 | 4 | H |
| 17 | buscar BRA | 05 | 5 | H |
| 18 | buscar BRZ (salta) | 02 | 2 | H |
| 19 | buscar HLT | 06 | 6 | M |

Ocho misses y once hits.

**Las fórmulas.** En la clase anterior viste que la CPU ejecuta $4n + 4$ instrucciones; cada vuelta suma además una lectura del dato, así que hay

$$
(4n + 4) + n = 5n + 4
$$

accesos. Los misses son todos compulsory misses: el programa toca 8 buzones distintos (00 a 07) y ninguno comparte línea con otro, así que después de la primera vez siempre hay un hit. Para $n \geq 1$ hay 8 misses y $5n - 4$ hits. Con $n = 1$: 9 accesos, 8 misses, 1 hit (el BRZ que salta). Con $n = 0$ no hay vuelta y los 4 accesos son misses, por eso la fórmula empieza en 1.

**Tiempo medio.** Con $n = 3$, $f = 8/19$ y el tiempo medio es $4 + \frac{8}{19} \cdot 100 \approx 46$ ciclos. Con $n = 100$ hay 504 accesos y siguen siendo 8 misses: $4 + \frac{8}{504} \cdot 100 \approx 5{,}6$ ciclos. Cuantas más vueltas, más se reparte el costo de los compulsory misses.

**El dato en el 13.** Ahora SUB 13 lee un buzón de la línea 3, la misma que la instrucción del 03. En cada vuelta, la búsqueda del 03 echa al 13 y la lectura del 13 echa al 03:

| # | Acceso | Buzón | Línea | Resultado |
| --- | --- | --- | --- | --- |
| 1 a 7 | INP, OUT, BRZ, SUB, dato, OUT, BRA | 00, 01, 02, 03, 13, 04, 05 | | 7 M |
| 8 | buscar BRZ | 02 | 2 | H |
| 9 | buscar SUB | 03 | 3 | M (estaba el 13) |
| 10 | leer el dato | 13 | 3 | M (estaba el 03) |
| 11 y 12 | OUT, BRA | 04, 05 | | 2 H |
| 13 | buscar BRZ | 02 | 2 | H |
| 14 | buscar SUB | 03 | 3 | M |
| 15 | leer el dato | 13 | 3 | M |
| 16 y 17 | OUT, BRA | 04, 05 | | 2 H |
| 18 | buscar BRZ (salta) | 02 | 2 | H |
| 19 | buscar HLT | 06 | 6 | M |

Doce misses y siete hits. Para $n \geq 1$: los 8 compulsory misses más 2 por cada vuelta después de la primera, $8 + 2(n - 1) = 2n + 6$ misses. Con $n = 100$ son 206 de 504: $4 + \frac{206}{504} \cdot 100 \approx 44{,}9$ ciclos, unas 8 veces más que los 5,6 de la versión original. Mover un solo dato cambió el tiempo medio por 8, sin cambiar ninguna instrucción ni la salida.

**Dónde va el dato.** La vuelta usa las líneas 2, 3, 4 y 5 una y otra vez. Un dato en un buzón que termine en 2, 3, 4 o 5 (12, 13, 14, 15, 22...) choca con la vuelta. En uno que termine en 7, 8 o 9 no choca con nada. Uno que termine en 0, 1 o 6 (10, 11, 16) tampoco agrega misses: comparte línea con el 00, el 01 o el 06, que se buscan una sola vez, al principio o al final. Lo comprobé con trazas para 10, 16 y 17: 8 misses con $n = 3$.

**Lo que no demuestra.** Esta caché guarda un buzón por línea. Las reales traen bloques de varias palabras, tienen varias líneas posibles por dirección y varios niveles. La idea, que hay hits cuando el programa repite y misses cuando dos direcciones se pelean una línea, se mantiene; los números no.

## 2. Caché y memoria virtual en otra fuente

1. Con la fórmula: $4 + f \cdot 100 = 5$, así que $f = 0{,}01$: hace falta que haya un hit en el 99 % de los accesos. Es lo que dice la diapositiva. El texto cuenta que en una simulación con el benchmark SPEC CPU2000, en una caché de primer nivel de tamaño estándar hubo un hit en el 97,5 % de unos 10 billones de accesos.
2. En el ejemplo, cambiar unas pocas direcciones hace que el porcentaje de hits baje del 100 % al 0 %, y el texto dice que el programa correría 10 veces más lento. Es lo mismo que el dato en el 13: las direcciones de la vuelta y del dato van a la misma línea y se echan entre sí, con la caché casi vacía.
3. El acceso al disco tarda unas 100 000 veces más que a la DRAM. De ahí el texto saca tres decisiones: mucha libertad para ubicar una página en cualquier frame (alta asociatividad), bloques grandes (las páginas) y escribir en el disco solo cuando se reemplaza una página modificada. Los hits los resuelve el hardware y los misses, el software: con un disco tan lento, ejecutar miles de instrucciones para atender un miss sigue siendo rápido en comparación.
4. Un cuadro posible:

| | Qué se copia | Dónde puede quedar | Quién resuelve un miss | Cuánto cuesta un miss | Cuándo se escribe abajo |
| --- | --- | --- | --- | --- | --- |
| Caché | Un bloque de la DRAM (en la clase, un buzón) | En una línea fija o en pocas | Un circuito | Ir a la DRAM: 100 ciclos en el ejemplo del MIT | Depende de la política de escritura |
| Memoria virtual | Una página del disco | En cualquier frame | El sistema operativo | Ir al disco: unas 100 000 veces más que la DRAM | Cuando se reemplaza una página modificada |

5. Con $p = 12$: hay $2^{32-12} = 2^{20}$ páginas virtuales, $2^{30-12} = 2^{18}$ frames físicos, y la tabla tiene una entrada por página virtual, $2^{20}$, alrededor de un millón. La diapositiva agrega que cada entrada lleva el frame y dos bits más, 20 bits, y que la tabla ocupa unos 20 millones de bits: por eso se guarda en la memoria principal y no en un circuito aparte.

> **Fuente:** [Computation Structures, unidades 14 y 16, diapositivas anotadas](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/), de Chris Terman, MIT OpenCourseWare. Solo se enlaza ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)); los resúmenes y el cuadro son propios.

## 3. Los accesos de dos programas

| # | Programa | Acceso | Página | Hace falta | Resultado |
| --- | --- | --- | --- | --- | --- |
| 1 | P | buscar 03 | 0 | X | física 043 |
| 2 | P | leer 15 | 1 | L | física 175 |
| 3 | P | escribir 15 | 1 | E | física 175 |
| 4 | P | escribir 07 | 0 | E | excepción: la página 0 de P no tiene permiso de escritura |
| 5 | P | leer 26 | 2 | L | page fault: el sistema operativo copia la página 2 en el frame 28, la tabla queda «frame 28, L E» y, al repetir la instrucción, física 286 |
| 6 | Q | buscar 03 | 0 | X | física 213 |
| 7 | Q | leer 15 | 1 | L | física 115 |
| 8 | Q | buscar 34 | 3 | X | física 094 |
| 9 | Q | escribir 34 | 3 | E | excepción: la página 3 no tiene permiso de escritura |
| 10 | Q | buscar 18 | 1 | X | excepción: la página 1 de Q no tiene permiso de ejecución |
| 11 | Q | leer 70 | 7 | L | excepción: la página 7 de Q está sin asignar; el sistema operativo decide |

El 03 de P va a la 043 y el de Q, a la 213; el 15 de P va a la 175 y el de Q, a la 115: misma dirección virtual, lugares distintos. El 34 de los dos programas va a la 094: el frame 09 está en las dos tablas, con permiso de leer y ejecutar. Es un frame compartido a propósito, por ejemplo el código de una biblioteca, y ninguno de los dos puede cambiarlo (acceso 9).

**El informe de Q: no lo firmaría.** La página 5 de Q está en el frame 17, con permiso de escribir, y el frame 17 es la página 1 de P, la de sus datos. Prueba: la virtual 15 de P va a la $17 \times 10 + 5 = 175$, y la virtual 55 de Q también va a la 175. Si Q escribe en su 55, cambia lo que P tiene en su 15. Que cada programa tenga su tabla no alcanza: lo que decide es qué frames figuran en cada tabla. Para darse cuenta había que comparar las columnas de frames, no solo ver que hay dos tablas.

**La corrección.** Darle a la página 5 de Q un frame libre que no figure en otra tabla. Si compartir el frame 17 fuera intencional, dejarlo solo con permiso de lectura en Q, y aun así Q podría leer los datos de P: habría que decidir si eso se quiere. **Su prueba:** después del cambio, traducir otra vez la 15 de P y la 55 de Q y comprobar que dan físicas distintas, y que una escritura de Q en su 55 no cambia lo que P lee en su 15.

**Lo que no demuestra.** Las tablas muestran qué puede nombrar cada programa. No muestran si el sistema operativo tiene errores, ni qué pasa con lo que queda en un frame cuando se le asigna a otro programa.

## 4. Del programa a la caché, paso a paso

Un recorrido posible:

```mermaid
flowchart TD
  accTitle: El recorrido de un acceso a memoria, de la dirección virtual a la caché
  accDescr: La CPU produce una dirección virtual. Si el TLB tiene la traducción, se usa; si no, la MMU lee la tabla de páginas. Si la página no está, hay un page fault y el sistema operativo la trae del disco y se repite la instrucción. Si falta el permiso, hay una excepción y decide el sistema operativo. Con la dirección física, si hay un hit responde la caché, y si hay un miss se lee la memoria principal.
  A[CPU: dirección virtual] --> B{¿El TLB tiene la página?}
  B -->|sí| E{¿Alcanza el permiso?}
  B -->|no| C[MMU: leer la tabla de páginas]
  C --> D{¿La página está en la memoria?}
  D -->|no| F[Page fault: el sistema operativo trae la página del disco]
  F --> A
  D -->|sí| G[Guardar la traducción en el TLB]
  G --> E
  E -->|no| H[Excepción: decide el sistema operativo]
  E -->|sí| I[Dirección física]
  I --> J{¿Hay un hit en la caché?}
  J -->|sí| K[Responde la caché]
  J -->|no| L[Leer la memoria principal y copiar en la línea]
```

Lo resuelven circuitos el TLB, la MMU y la caché; el sistema operativo, el page fault y las excepciones.

Los tres accesos de P:

| Acceso | TLB | Física | Línea 5 antes | Caché | TLB y línea 5 después |
| --- | --- | --- | --- | --- | --- |
| leer 15 | miss: solo tiene la página 0; la tabla da el frame 17 | 175 | la 175 | hit | TLB con las páginas 0 y 1; línea 5 con la 175 |
| leer 05 | hit: página 0, frame 04; el permiso L alcanza | 045 | la 175 | miss | línea 5 con la 045 |
| leer 15 | hit: página 1, frame 17 | 175 | la 045 | miss | línea 5 con la 175 |

**Por qué el tercero es un miss.** La traducción conserva el offset, y en este modelo el offset es la última cifra, que es la que elige la línea de la caché. Por eso toda dirección virtual terminada en 5 va a parar a una física terminada en 5 y a la línea 5, sea cual sea su página. La 05 y la 15 de P se pelean la misma línea, aunque estén en frames distintos. El curso del MIT aprovecha esto mismo al revés: si los bits que eligen la línea están dentro del offset, la caché puede empezar a buscar mientras la MMU traduce.

**Qué ve P.** Nada de esto: P solo ve sus direcciones virtuales y los valores que lee. No ve el TLB, ni la tabla, ni la caché, ni las físicas. Si mide cuánto tarda cada acceso, puede sospechar que uno fue un miss en algún nivel, porque tardó más. No puede saber, solo con eso, en qué nivel hubo un miss ni por qué.

> **Fuente:** que la caché trabaje con direcciones físicas y que pueda buscar la línea en paralelo con la traducción cuando los bits de la línea están en el offset sale de la [unidad 16 de Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) (diapositivas «Using Caches with Virtual Memory» y «Best of Both Worlds: Overlapped Operation»), de Chris Terman, MIT OpenCourseWare, que solo se enlaza ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)). El diagrama, las tablas y las trazas son propios.
