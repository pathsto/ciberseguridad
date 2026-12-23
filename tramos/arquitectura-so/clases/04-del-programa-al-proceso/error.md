# El informe sobre el contador

Caso ficticio. Para el informe del laboratorio, alguien juntó tres cosas de esta clase: el programa `contador` de la primera lectura, con sus procesos 2301 y 2302; las corridas del simulador del tramo 3 de la práctica, `-P c3:i,c1 -L 3` y `-P i,c1:c3 -L 3`; y la salida de `ps` de Iván de la tercera lectura. Las tablas de `contador`, para que no tengas que volver:

| Página | Qué guarda | Proceso 2301 | Proceso 2302 |
| --- | --- | --- | --- |
| 0 | instrucciones | frame 12, leer y ejecutar | frame 12, leer y ejecutar |
| 1 | datos | frame 05, leer y escribir | frame 08, leer y escribir |
| 2 | pila | frame 17, leer y escribir | frame 21, leer y escribir |

Pidió una explicación y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

1. El archivo `contador` que está en el disco no es un proceso: pasa a ser uno cuando el sistema operativo carga lo que necesita, le arma la pila, le abre los tres archivos estándar y salta a su primera instrucción.
2. La dirección virtual 24 del proceso 2302 va a la física 174, la misma que la del 2301, porque los dos procesos ejecutan el mismo programa.
3. La dirección virtual 03 de los dos procesos va a la física 123: comparten el frame de las instrucciones, y ninguno de los dos puede escribir ahí.
4. Con `-P c3:i,c1 -L 3`, todo tarda 9 ticks y la CPU queda sin uso en 3 de ellos, porque cuando el proceso 1 inicia su entrada y salida no queda otro proceso listo.
5. Con `-P i,c1:c3 -L 3`, que tiene los mismos trabajos en el otro orden, todo tarda 6 ticks.
6. Cuando el sistema operativo saca al 2301 de la CPU para darle su turno al 2302, el 2301 pasa a bloqueado hasta que el scheduler lo vuelva a elegir.
7. En la salida de Iván, la `S` de las dos copias de `bash espera.sh` quiere decir que cada una espera un evento, que termine su `sleep`, y no que espera su turno en la CPU.
8. En la salida de Iván, quién creó a cada `sleep 600` se ve en su PID: el kernel le da a cada hijo el número que sigue al de su padre, como al 846, hijo del 845.

Antes de hacer las cuentas, anotá tu veredicto para cada afirmación. Después traducí, trazá y leé las definiciones que haga falta. Para cada afirmación equivocada, escribí la traducción, la traza o la definición que la refuta, y la afirmación que sí firmarías. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
