# El informe sobre el sumador

Caso ficticio. Para el informe del laboratorio, alguien juntó tres cosas de esta clase: el programa `sumador` de la primera lectura, un proceso, el 3120, con dos hilos; las corridas de `x86.py` de la segunda lectura, con `looping-race-nolock.s`; y la salida de `ps -L` de Ana de la tercera. La tabla de `sumador`, para que no tengas que volver:

| Página | Qué guarda | Frame | Permisos |
| --- | --- | --- | --- |
| 0 | instrucciones | 12 | leer y ejecutar |
| 1 | datos globales | 05 | leer y escribir |
| 2 | pila del hilo 1 | 17 | leer y escribir |
| 3 | pila del hilo 2 | 23 | leer y escribir |

Pidió una explicación y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

1. La dirección virtual 13 va a la física 053 en los dos hilos de `sumador`: los dos traducen con la tabla del proceso.
2. La dirección virtual 33 va a la física 233 y la 23, a la 173, la use el hilo 1 o el hilo 2: aunque cada hilo tenga su pila, la tabla es una sola.
3. Si el hilo 1 escribe en la 33 por un error, la MMU deja pasar la escritura y pisa la pila del hilo 2: la página 3 tiene permiso de escribir, y la tabla no dice de qué hilo es cada página.
4. Cuando el sistema operativo pasa del hilo 1 al hilo 2 de `sumador`, guarda los registros del hilo 1 en su bloque de control del hilo, carga los del hilo 2 y cambia a la tabla de páginas del hilo 2.
5. Con `-a bx=2 -i 2`, la 2000 termina en 4: cada hilo carga, suma y guarda con su propio `%ax`, así que uno no le pisa la suma al otro.
6. Con `-a bx=1 -i 3`, la 2000 termina en 2. Eso prueba que `looping-race-nolock.s` no tiene una race condition: con dos hilos, el resultado es el correcto.
7. En la salida de Ana, las tres filas de `./hilos 1000 600` tienen el mismo PID, el 941, porque son tres hilos del mismo proceso.
8. En la salida de Ana, los tres hilos usan los mismos archivos abiertos: si el hilo B cierra su salida estándar, el hilo A tampoco puede seguir escribiendo por ella en la terminal.

Antes de hacer las cuentas, anotá tu veredicto para cada afirmación. Después traducí, trazá y leé las definiciones que haga falta. Para cada afirmación equivocada, escribí la traducción, la traza o la definición que la refuta, y la afirmación que sí firmarías. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
