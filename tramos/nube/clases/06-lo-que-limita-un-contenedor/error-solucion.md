# Solución: las notas sobre los subtítulos

Las equivocadas son la **3**, la **4** y la **6**.

## Las tres equivocadas

**4. Por el socket puede dar cualquier orden.** **La refuta F2:** el programa ya reinicia otro contenedor con esta misma configuración, y reiniciar no es mirar. `:ro` impide cambiar el archivo del socket, y no mandar un pedido por él. Docker no distingue: quien se conecta puede pedir todo. **Prueba mínima:** en una máquina descartable, pedirle a Docker por ese socket que cree un contenedor vacío, sin lanzarlo, y ver que aparece en la lista. Es la sección 3 de `salidas-docker.txt`. **Qué hacía falta:** preguntar qué cambia un pedido.

**3. Hay otra forma de llegar a los videos.** El montaje no deja cambiarlos, y hasta ahí la nota acierta. Pero **la refutan el tercer montaje y F4:** por el socket se le puede pedir a Docker, que es root, otro contenedor con la misma carpeta y con escritura. **Prueba mínima:** en la misma máquina, crear por el socket un contenedor con una carpeta de prueba montada sin `:ro`, y ver con `docker inspect` que quedó con escritura. **Qué hacía falta:** leer los montajes juntos, y no de a uno. El límite más fuerte vale lo que vale el más flojo.

**6. El kernel sigue siendo el mismo.** **La refuta la idea de base de la clase:** un contenedor usa el kernel de la máquina. Sin capabilities hay menos formas de llegar a una falla, y no ninguna. Importa por F3: nadie leyó ese código. **Prueba mínima:** `uname -r`, que muestra la versión del kernel, da lo mismo adentro y afuera. Eso solo no prueba que sea el mismo, pero acá no hay ninguna máquina virtual que traiga otro. **Qué hacía falta:** distinguir «es más difícil» de «no se puede».

## Las que se sostienen

- **1:** `User` empieza con 10001. El 988 es el grupo. Con el socket puede hacer que Docker actúe como root afuera, y adentro sigue siendo 10001.
- **2:** el filtro viene puesto, y `SecurityOpt` no tiene `seccomp=unconfined`. F4 dice que Docker está como viene.
- **5** se parece a la 3, porque las dos hablan de dos campos juntos. Esta los junta bien: el socket no pasa por la red.
- **7:** `Memory` es 536870912, que son 512 MB.
- **8:** F2 usa el socket. Una salida es que un programa de la máquina reinicie «reproductor» cuando aparece un archivo nuevo en `listos`.
- **9:** la comprobación mira cómo se lanzó, y no qué hace el código.
