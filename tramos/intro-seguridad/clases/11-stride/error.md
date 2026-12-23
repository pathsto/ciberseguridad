# La revisión de La Resma

## Diez afirmaciones (20 min)

**Caso ficticio.** La Resma es un local de fotocopias. Alguien revisó su sistema con STRIDE. Estas son las constancias:

- **A.** El estudiante sube un archivo por la página y deja su nombre y su correo. No tiene cuenta. La página le da un número de trabajo.
- **B.** El programa de pedidos guarda los archivos en la carpeta de trabajos. No consta quién puede abrir esa carpeta.
- **C.** La página funciona con TLS.
- **D.** Cada empleado entra al programa de impresión con su propia cuenta. El programa anota en una lista quién imprimió cada trabajo y a qué hora. Los empleados pueden editar esa lista.
- **E.** Para retirar un trabajo alcanza con decir su número.
- **F.** Los precios los cambia solo el dueño. El lunes se probó con la cuenta de un empleado y el programa lo rechazó.
- **G.** Cada archivo se borra a las 48 horas. No consta si hay copias.
- **H.** Nadie avisó nunca que le hubieran leído un archivo.

El informe de revisión tiene **cuatro errores**:

1. Retirar un trabajo ajeno diciendo su número corresponde a Spoofing, anotado en el estudiante.
2. Que la cuenta de un empleado permita cambiar los precios, tarea del dueño, corresponde a Elevation of privilege, y consta un control probado.
3. Que un empleado niegue haber impreso un trabajo está resuelto, porque la lista del programa muestra quién lo hizo y a qué hora.
4. Que alguien cambie sin permiso un archivo guardado antes de que se imprima corresponde a Tampering en la carpeta de trabajos, porque ya no es el que se subió.
5. Que la carpeta se llene y la página ya no reciba trabajos corresponde a Tampering en la carpeta de trabajos: alguien agregó archivos.
6. Que un extraño lea un archivo de la carpeta tiene control, porque la página funciona con TLS.
7. La misma carpeta puede tener dos filas: una de Information disclosure y otra de Denial of service.
8. El borrado a las 48 horas es un control parcial: acorta el tiempo para leer un archivo y no dice nada de las copias.
9. Que un estudiante niegue haber encargado un trabajo sigue abierto, porque el nombre y el correo los escribe quien quiera.
10. La fila sobre la lectura de archivos se puede sacar: nunca hubo un aviso de que pasara.

Antes de ver la referencia, elegí los cuatro números. Para cada uno escribí la constancia o la regla que lo refuta, la frase corregida y qué pregunta se dejaría de hacer por creerlo. Después defendé dos afirmaciones que dejarías como están, con su constancia.
