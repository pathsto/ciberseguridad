# La revisión de La Resma

## Diez afirmaciones (20 min)

**Caso ficticio.** La Resma es un local de fotocopias. Alguien revisó su sistema con STRIDE. Estas son las constancias:

- **A.** El estudiante sube un archivo por la página y deja su nombre y su mail. No tiene cuenta. La página le da un número de trabajo.
- **B.** El programa de pedidos guarda los archivos en la carpeta de trabajos. No consta quién puede abrir esa carpeta.
- **C.** La página funciona con TLS.
- **D.** Cada empleado entra al programa de impresión con su propia cuenta. El programa anota en una lista quién imprimió cada trabajo y a qué hora. Los empleados pueden editar esa lista.
- **E.** Para retirar un trabajo alcanza con decir su número.
- **F.** Los precios los cambia solo el dueño. El lunes se probó con la cuenta de un empleado y el programa lo rechazó.
- **G.** Cada archivo se borra a las 48 horas. No consta si hay copias.
- **H.** Nadie avisó nunca que le hubieran leído un archivo.

El informe de revisión tiene **cuatro errores**:

1. Que alguien retire un trabajo ajeno diciendo su número corresponde a Spoofing, anotado en el estudiante.
2. Que un empleado cambie los precios corresponde a Elevation of privilege, y consta un control probado.
3. Que un empleado niegue haber impreso un trabajo está resuelto, porque la lista muestra quién lo hizo.
4. Que alguien cambie sin permiso un archivo guardado antes de que se imprima corresponde a Tampering en la carpeta de trabajos.
5. Que la carpeta se llene y la página ya no reciba trabajos corresponde a Tampering, porque alguien agregó archivos.
6. Que un extraño lea un archivo de la carpeta tiene control, porque la página funciona con TLS.
7. La misma carpeta puede tener una fila de Information disclosure y otra de Denial of service.
8. El borrado a las 48 horas acorta el tiempo en que se puede leer un archivo de la carpeta, y no dice nada de las copias.
9. Que un estudiante niegue haber encargado un trabajo sigue abierto, aunque la página le pida nombre y mail.
10. La fila sobre la lectura de archivos se puede sacar, porque nunca hubo un aviso de que pasara.

Antes de ver la referencia, elegí los cuatro números. Para cada uno escribí la constancia o la regla que lo refuta, la frase corregida y qué pregunta se dejaría de hacer por creerlo. Después defendé dos afirmaciones que dejarías como están, con su constancia.
