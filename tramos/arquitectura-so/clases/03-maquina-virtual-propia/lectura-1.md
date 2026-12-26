# Una computadora dentro de un programa

En el video, el hipervisor arma con un solo servidor varias máquinas que no saben unas de otras, cada una con su sistema operativo. Vas a armar una así; para usarla bien, conviene saber quién ejecuta lo que pasa adentro.

## Las piezas

- La computadora real es el **host** (anfitrión). La máquina virtual, con su sistema operativo, es el **guest** (invitado).
- El **hipervisor** (*hypervisor*), también llamado monitor de máquina virtual (*virtual machine monitor*, VMM), es el software que reparte el hardware real entre los guests.
- Un hipervisor de **tipo 1** corre directamente sobre el hardware, como KVM, Hyper-V o VMware ESXi. Uno de **tipo 2** es una aplicación de un sistema operativo host, como VirtualBox, VMware Workstation o QEMU. En la práctica vas a usar VirtualBox: tipo 2.

## El problema

Un sistema operativo está escrito para mandar en la máquina. Para cada programa arma una **tabla de páginas**, que dice en qué frame (marco) de la memoria física está cada página del programa y qué se puede hacer con ella. En cada acceso, una parte de la CPU, la MMU, traduce la dirección con esa tabla. Si la página no está en la memoria o falta un permiso, la MMU produce una excepción: la CPU salta al sistema operativo, que la atiende. El sistema operativo también le habla al disco y a la placa de red. Para eso usa **instrucciones privilegiadas**, que solo se pueden ejecutar en el modo más privilegiado de la CPU.

Si el sistema guest corriera con ese privilegio sobre la CPU real, mandaría en la computadora real, con la memoria del host y de los otros guests. Y simular cada instrucción con un programa sería muy lento.

## Ejecución directa, con traps

La salida es la **ejecución directa limitada** (*limited direct execution*). El hipervisor hace saltar la CPU a la primera instrucción del guest y lo deja correr **directamente en la CPU real**, pero con menos privilegio del que el guest cree tener. Sumas, saltos, lecturas y escrituras de su propia memoria: todo eso lo ejecuta la CPU real, sin traducir nada.

Cuando el guest intenta una operación privilegiada, la CPU no la hace: salta al hipervisor, igual que una excepción de la MMU salta al sistema operativo. El hipervisor hace lo que corresponde en nombre del guest y lo deja seguir donde estaba. A esto se lo llama **trap-and-emulate** (atrapar y emular): el salto es el trap.

```mermaid
flowchart LR
  accTitle: Quién ejecuta cada instrucción del guest
  accDescr: La CPU real busca la instrucción siguiente del guest. Si es una instrucción común, la ejecuta ella misma y sigue. Si es privilegiada, no la ejecuta: salta al hipervisor, que la emula y devuelve el control al guest en la instrucción siguiente.
  A[La CPU real busca la instrucción del guest] --> B{¿Es privilegiada?}
  B -->|no| C[La ejecuta la CPU real, directo]
  B -->|sí| D[Salta al hipervisor]
  D --> E[El hipervisor la emula]
  E --> F[El guest sigue]
  C --> F
```

En 1974, Gerald Popek y Robert Goldberg escribieron qué tiene que cumplir un hipervisor: que un programa se comporte como en una máquina real equivalente, que el hipervisor controle todos los recursos y que la gran mayoría de las instrucciones se ejecute sin que intervenga. Y mostraron cuándo se puede: si toda instrucción que podría afectar al hipervisor es privilegiada, siempre salta a él. La arquitectura x86 no cumplía esa condición; entre 2005 y 2006, Intel y AMD agregaron extensiones, VT-x y AMD-V, con las que el hipervisor corre en un nivel de privilegio más alto que el guest.

## Un caso resuelto

Caso ficticio. En una máquina virtual que llamamos Norte corre Linux. Estas son cinco cosas que pasan adentro, y quién las ejecuta:

| # | Lo que hace el guest | Quién lo ejecuta | Por qué |
| --- | --- | --- | --- |
| 1 | Un programa suma dos números | La CPU real, directo | Es una instrucción común |
| 2 | El programa lee un dato de su memoria | La CPU real, directo | Lectura común; la dirección se traduce (lo ves en el bloque siguiente) |
| 3 | El programa salta al comienzo de una vuelta | La CPU real, directo | Cambia el contador de programa, nada más |
| 4 | El Linux de Norte, al arrancar, instala sus exception handlers (las rutinas que atienden las excepciones) | Salta al hipervisor | Es una operación privilegiada: el hipervisor anota dónde están, para pasarle después las excepciones que le tocan |
| 5 | El Linux de Norte escribe un bloque en su disco | Salta al hipervisor | El disco del guest no es un disco real: VirtualBox lo guarda como un archivo en el host |

Tres de cinco van directo. En un programa real, casi todas las instrucciones son como las de las filas 1 a 3: esa es la tercera condición de Popek y Goldberg, y es lo que hace que el trabajo de un programa guest corra en la CPU real y no en una simulación.

Ojo con la fila 5: el sistema guest cree que habla con un disco, pero cada acceso pasa por el hipervisor, que lee o escribe un archivo del host. Por eso una máquina virtual de VirtualBox creada en Windows puede correr en Linux: es un conjunto de archivos.

## Las CPU de la máquina virtual

Al crear la máquina virtual elegís cuántas **CPU virtuales** (*vCPU*) ve el guest. Una CPU virtual no es un circuito aparte: es tiempo de una CPU real, que el hipervisor reparte entre las máquinas virtuales como un sistema operativo reparte la CPU entre programas. Para pasar de una máquina a otra guarda todo el estado de la que sale, incluido el privilegiado, y carga el de la que entra. Con 2 CPU virtuales en un host de 4 núcleos, en cada momento hay como mucho 2 núcleos ejecutando instrucciones de Norte.

> **Fuente:** los tipos de hipervisor, las extensiones VT-x y AMD-V y el nivel de privilegio del hipervisor se adaptaron de [Hipervisor](https://es.wikipedia.org/w/index.php?title=Hipervisor&oldid=176741053) y de [Virtualización x86](https://es.wikipedia.org/w/index.php?title=Virtualizaci%C3%B3n_x86&oldid=176165506); las tres propiedades y la condición de Popek y Goldberg, de [Popek and Goldberg virtualization requirements](https://en.wikipedia.org/w/index.php?title=Popek_and_Goldberg_virtualization_requirements&oldid=1389745096), en inglés; los tres, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). La ejecución directa limitada, la instalación de los exception handlers y el cambio de máquina salen del apéndice B, «Virtual Machine Monitors», de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta). Que el disco del guest sea un archivo en la carpeta de la máquina virtual y que una máquina creada en Windows pueda correr en Linux salen del [manual de VirtualBox 7.2](https://www.virtualbox.org/manual/), de Oracle (secciones «Creating a New Virtual Machine» y «About Oracle VirtualBox»), que solo se enlaza y se resume con palabras propias. Cambios: recorte, traducción y reordenamiento de los artículos de Wikipedia; el diagrama y el caso de Norte son propios.
