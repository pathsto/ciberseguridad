# La explicación del sobrino

Caso ficticio. Después de probar el programa de etiquetas, el sobrino de Marta escribió para el registro del servidor una explicación de cómo funciona un contenedor en la máquina virtual de la ferretería, con Debian 13. Las cuentas y el árbol son los de la clase 9: `marta` es la 1000, `tomas` la 1001 y `ferreteria` el grupo 1003; `sueldos.txt` es `-rw------- marta ferreteria`. La máquina virtual tiene 4 CPU asignadas, y todos los contenedores de la explicación usan la imagen `alpine:3.22`, como en las lecturas y en la práctica, con su `nproc`, que es el de BusyBox, y la configuración de Docker de siempre.

Es ordenada y suena segura. **Tiene tres afirmaciones equivocadas.**

1. Si `uname -r` da lo mismo en un contenedor de Alpine y en la máquina virtual, el contenedor usa el núcleo de la máquina virtual, aunque su `/etc/os-release` diga Alpine.
2. Si corro la misma imagen con Docker Desktop en una Mac, `uname -r` adentro va a mostrar el núcleo de la máquina virtual con Linux que administra Docker Desktop, no el de macOS.
3. Desde la máquina virtual, `ps` muestra el `sleep` del contenedor con un PID común; adentro, ese mismo proceso es el PID 1.
4. Con `--cpus 1`, `nproc` adentro del contenedor muestra 1, igual que en una máquina virtual con una sola CPU asignada: así se comprueba que el tope se aplicó.
5. Con `--memory 64m`, `memory.max` adentro dice `67108864`, aunque `free -m` muestre la memoria de toda la máquina virtual: el tope lo lleva el grupo de control.
6. Un archivo que root crea desde el contenedor en una carpeta montada con `-v` queda en la máquina virtual con dueño `root`.
7. Root del contenedor no puede leer `sueldos.txt` en una carpeta montada: es root solo dentro del contenedor, y para la máquina virtual es una cuenta sin privilegios.
8. Montar con `:ro` frena a las cuentas comunes, pero no a root del contenedor: con `CAP_DAC_OVERRIDE` saltea los permisos y puede escribir igual en la carpeta.
9. Con `--user 1001:1001`, el núcleo compara el 1001 con la dueña de cada archivo, aunque el `/etc/passwd` del contenedor no tenga ninguna cuenta con ese número.

Antes de buscar nada, anotá tu veredicto para cada afirmación. Después buscá en las lecturas, en tus salidas de la práctica y en la documentación lo que la decide. Para cada afirmación equivocada, escribí qué dato o qué documento la refuta y la afirmación que sí firmarías; si tenés tu máquina virtual a mano, decí también la prueba mínima que lo muestra. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
