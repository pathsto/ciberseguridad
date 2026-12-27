# Solución: el informe sobre el disquete

Las equivocadas son la **2**, la **4** y la **8**.

## Las tres equivocadas

**2. El contenido no dice el nombre.** **Evidencia:** el primer byte de la entrada 5 es `e5`, y ahí estaba la letra que falta. `LISTA` cierra igual de bien con un listado de pistas. En `armar.py` se ve que era `LISTA.TXT`. **Prueba mínima:** mirar el byte 9792 de la imagen, donde empieza esa entrada: hay un `e5`, y no una letra. **Qué hacía falta:** separar lo que se lee en la entrada de lo que uno completa. Se escribe `_ISTA.TXT`.

**4. Medir lo justo no es estar completo.** **Evidencia:** el hash no es el de antes de borrar. En el renglón 57, el socio 056 se corta y sigue «Sabado 21 de agosto de 2027», que es de otro archivo. **Prueba mínima:** comparar `sha256sum trabajo/recuperado-4.txt` con `hashes-antes.csv`. Tienen que ser distintos. **Qué hacía falta:** saber que `icat` sigue leyendo clusters libres hasta llegar al tamaño de la entrada. Por eso el tamaño da bien aunque falte una parte.

**8. Esa fecha es de otra cosa.** **Evidencia:** en `istat`, las 16:36 del 23 de agosto están al lado de `Written`, la última escritura del contenido. La entrada no trae una fecha de borrado. **Prueba mínima:** pedir `istat` de la entrada 6 y leer el nombre de cada fecha. No hay ninguna de borrado. **Qué hacía falta:** leer qué registra cada fecha antes de usarla. La última que hay no es la del último hecho. Lo que se puede decir es que a esa hora todavía existía, si el reloj estaba bien.

## Las que se sostienen y se les parecen

- **1** es correcta: las entradas 4, 5 y 6 empiezan con `e5`. En la 3 también hay un `e5`, y no está en el primer byte.
- **3** se parece a la 4: las dos dicen que un archivo volvió entero. La 3 se apoya en el hash, y la 4, en el tamaño.
- **5** es correcta. Parece un error de copia, y es lo que hace `icat`: para completar la entrada 4 tomó los clusters 11 y 12, que eran de la 5.
- **6** es correcta: el cluster 15 es hoy de `GRILLA.TXT`, y el mismo texto se ve al sacar la entrada 7.
- **7** se parece a la 8: las dos hablan de cuándo se borró. La 7 no pone una fecha: dice qué pasó antes, y avisa qué supone. Dos archivos no usan el mismo cluster a la vez.
- **9** es correcta: la entrada tiene nombre, tamaño, fechas y un cluster. No hay cuentas ni personas.

**Para Marta:** con la 4 mal, no se pedirían datos que faltan. La lista llega al socio 055.
