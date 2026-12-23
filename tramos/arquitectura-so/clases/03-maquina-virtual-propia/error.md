# El informe de la máquina Delta

Caso ficticio. En la computadora del laboratorio, con 6 núcleos físicos, 12 hilos y 16 GB de memoria, alguien creó en VirtualBox una máquina virtual, Delta, con Debian sin escritorio y 4 GB de memoria base. Delta usa el modelo de la clase: páginas de 10, la primera cifra de la dirección virtual es la página, y la dirección real es $\text{frame real} \times 10 + \text{offset}$. Adentro corre un programa, H.

La tabla de H, que arma el Debian de Delta, pone la página 3 en el frame del guest 8 y la página 6 en el frame del guest 2; las demás, sin asignar. La tabla del hipervisor para Delta pone el frame del guest 2 en el frame real 09 y el 8 en el frame real 14.

Quien la creó pidió una explicación para el informe del laboratorio y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

1. Mientras Delta corre, al resto de los programas del host le quedan unos 12 GB: los 4 GB de memoria base no están disponibles para el host.
2. La dirección virtual 35 de H va a la dirección real 145.
3. El hipervisor traduce cada instrucción de Debian a instrucciones del host antes de ejecutarla; por eso cualquier cálculo tarda bastante más en Delta que en el host.
4. Delta arrancó su propio kernel de Linux; un contenedor que corriera en este host usaría el kernel del host, el mismo que los demás contenedores.
5. La dirección virtual 61 de H va a la dirección real 021, porque la tabla de H pone la página 6 en el frame 2.
6. Que `free -m` muestre en Delta un total algo menor que 4096 no prueba que VirtualBox o el host se hayan quedado con memoria de Delta.
7. Asignarle a Delta 12 CPU virtuales sigue las recomendaciones del manual de VirtualBox, porque la computadora tiene 12 hilos.
8. Aunque el Debian de Delta cambie como quiera las tablas de sus programas, H no puede llegar a un frame real que la tabla del hipervisor para Delta no incluya.

Antes de hacer las cuentas, anotá tu veredicto para cada afirmación. Después traducí cada dirección y hacé las cuentas que haga falta. Para cada afirmación equivocada, escribí la cuenta, la traducción o la regla que la refuta, y la afirmación que sí firmarías. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
