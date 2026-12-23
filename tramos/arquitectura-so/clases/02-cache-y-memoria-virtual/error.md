# La explicación del informe

Caso ficticio. Un programa, R, corre con memoria virtual en el modelo de la clase: páginas de 10, la primera cifra de la dirección virtual es la página y la física es $\text{frame} \times 10 + \text{offset}$. Esta es su tabla de páginas (L es leer, E es escribir y X es ejecutar):

| Página | Estado | Permisos |
| --- | --- | --- |
| 0 | frame 21 | L X |
| 1 | frame 05 | L E |
| 2 | en el disco | L E |
| 3 a 9 | sin asignar | |

La caché es la de la clase: 10 líneas, trabaja con la dirección **física** y cada dirección va a la línea de su última cifra. Empieza vacía. R hace estos accesos, en orden: busca la instrucción del 03, lee el 17, escribe en el 17, lee el 25 y busca la instrucción del 04.

Alguien pidió una explicación de lo que pasa en estos accesos y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

- **A.** La dirección virtual 17 va a la física 057.
- **B.** Escribir en el 03 está permitido: la página 0 se puede leer, y si una página se puede leer, se puede escribir.
- **C.** La dirección virtual 03 va a la física 213.
- **D.** La búsqueda de la instrucción del 04 es un miss de caché, aunque el 04 esté en la misma página que el 03.
- **E.** Como la página 2 no está en la memoria, leer el 25 es un error del programa, y el sistema operativo lo termina.
- **F.** Si los hits de la caché pasaran del 90 % de los accesos al 95 %, con 4 ciclos de caché y 100 de memoria, el tiempo medio bajaría a la mitad.
- **G.** La escritura en el 17, justo después de leerlo, es un hit de caché: la física 057 ya está en la línea 7.
- **H.** Las direcciones virtuales 07 y 17 de R se pelean la misma línea de la caché, aunque estén en páginas y frames distintos.

Antes de hacer las cuentas, anotá tu veredicto para cada afirmación. Después traducí cada dirección, seguí la caché y hacé las cuentas que haga falta. Para cada afirmación equivocada, escribí la cuenta, la traducción o la fila de la tabla que la refuta, y la afirmación que sí firmarías. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
