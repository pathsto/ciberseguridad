# Solución: el informe de la máquina Delta

Las equivocadas son la **3**, la **5** y la **7**.

- **La 3 está mal.** El hipervisor no traduce las instrucciones del guest: con la ejecución directa limitada, las instrucciones comunes de Debian, sumas, saltos, lecturas de su memoria, las ejecuta la CPU real directamente. Solo las operaciones privilegiadas saltan al hipervisor. Traducir cada instrucción es lo que hace un emulador, y por eso un emulador es mucho más lento. La que firmaría: «Las instrucciones comunes de Debian las ejecuta directamente la CPU real; solo las operaciones privilegiadas, como acceder al disco o a la red, saltan al hipervisor».
- **La 5 está mal.** La 61 está en la página 6, con offset 1. La tabla de H pone la página 6 en el frame del guest 2: la física del guest es $2 \times 10 + 1 = 21$. Ahí se quedó la afirmación. Falta la tabla del hipervisor, que pone el frame del guest 2 en el frame real 09: la real es $9 \times 10 + 1 = 91$, la 091. La que firmaría: «La 61 de H va a la física del guest 21 y a la dirección real 091». El 021 es lo que cree el Debian de Delta, no un lugar de la memoria real.
- **La 7 está mal.** Las dos reglas del manual dan 6: la mitad de los 12 hilos, y los 6 núcleos físicos sin contar hilos. La que firmaría: «Según el manual de VirtualBox, a Delta no conviene darle más de 6 CPU virtuales». Tener 12 hilos no autoriza 12 CPU virtuales: el manual cuenta la mitad.

Las correctas y su respaldo:

- **1:** el manual de VirtualBox dice que la memoria base se le pide al host al arrancar y no está disponible para él mientras la máquina corre: $16 - 4 = 12$ GB para todo lo demás.
- **2:** la 35 está en la página 3, offset 5; frame del guest 8, física del guest 85; frame real 14, real $14 \times 10 + 5 = 145$.
- **4:** según el texto de Docker, cada máquina virtual arranca su sistema operativo completo, con su kernel, y los contenedores de una máquina comparten el kernel de esa máquina.
- **6:** según su página de manual, el total de `free` no cuenta unas partes reservadas ni el código del kernel: da un poco menos que la memoria asignada.
- **8:** el Debian de Delta solo puede poner las páginas de H en frames del guest, y cada uno pasa por la tabla del hipervisor, que el guest no escribe. Si un frame real no está en esa tabla, ninguna dirección de H lo nombra.

> **Fuente:** la memoria base y las dos reglas para las CPU salen del [manual de VirtualBox 7.2](https://www.virtualbox.org/manual/topics/create-vm.html), de Oracle (secciones «Creating a New Virtual Machine» y «Processor Tab»); el kernel de las máquinas virtuales y de los contenedores, de [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker; el total de `free`, de [free(1)](https://man7.org/linux/man-pages/man1/free.1.html). Los tres solo se enlazan. El caso de Delta, sus tablas y las traducciones son propios.
