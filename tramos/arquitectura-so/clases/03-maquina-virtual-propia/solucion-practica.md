# Una resolución de referencia

Los tramos 1 a 3 dependen de tu computadora: acá va el razonamiento que tus números tienen que sostener.

## 1. Tu host, antes de instalar

**CPU.** Calculá las dos reglas por separado: la mitad de los hilos y los núcleos físicos. Con dos hilos por núcleo dan lo mismo; con uno, dan distinto, y seguir las dos es quedarte con la menor. Para un servidor sin escritorio, 1 o 2 CPU virtuales alcanzan para empezar.

**Memoria.** La cuenta es «memoria libre con lo de siempre abierto menos la memoria base», y tiene que dejarle al host con qué trabajar. Con 1 GB o 2 GB, Debian sin escritorio cumple lo que recomienda su guía.

**La imagen.** VirtualBox ejecuta las instrucciones del guest directamente en la CPU real, así que el guest tiene que estar escrito para esa CPU: su manual dice que en un host Arm hay que usar un sistema para Arm. Y en Arm, VirtualBox 7.2 solo corre en macOS con procesador Apple y, como función experimental, en Windows 11: con Linux en Arm, el tramo 2 va en otra computadora.

## 2. Debian en VirtualBox

- `nproc` muestra la cantidad que elegiste, y cambia cuando la cambiás con la máquina apagada.
- El total de `free -m` queda un poco por debajo de la memoria base: no cuenta unas partes reservadas ni el código del kernel.
- `systemd-detect-virt` responde `oracle`, el nombre que usa para VirtualBox: el guest puede darse cuenta de que está en una máquina virtual.
- `uname -m` muestra `x86_64` en una imagen amd64 y `aarch64` en una arm64: la misma arquitectura que el host.
- La memoria libre del host: según el manual de VirtualBox, la memoria base no está disponible para el host mientras la máquina corre, así que esperabas que bajara más o menos eso. Si bajó menos, no lo des por refutado con una medición: cada herramienta cuenta «libre» a su manera. Anotá qué columna miraste y repetí.

**Lo que no demuestra.** Que el guest vea 2 CPU no dice cuánto tiempo de CPU real recibe.

> **Fuente de los tramos 1 y 2:** las dos reglas para las CPU, la memoria base y que en un host Arm haya que usar un sistema para Arm salen del [manual de VirtualBox 7.2](https://www.virtualbox.org/manual/), de Oracle (secciones «Creating a New Virtual Machine», «Processor Tab» y [«Arm Host Limitations»](https://www.virtualbox.org/manual/topics/installation.html#arm-host-limitations)), que solo se enlaza; lo que pide Debian sin escritorio, de la [Guía de instalación de Debian GNU/Linux](https://www.debian.org/releases/stable/amd64/ch03s04.es.html), §3.4; qué muestran los comandos, de [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html), [free(1)](https://man7.org/linux/man-pages/man1/free.1.html), [proc_meminfo(5)](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html) y [systemd-detect-virt(1)](https://man7.org/linux/man-pages/man1/systemd-detect-virt.1.html), que solo se enlazan. El razonamiento es propio.

## 3. Qué se virtualiza

Según el texto: una máquina virtual usa su propio kernel, arranca un sistema operativo completo, trae la aplicación, sus bibliotecas y el sistema entero, y la separa el límite de hardware que crea el hipervisor, que es la separación más fuerte. Un contenedor es un proceso: usa el kernel del host, compartido con los demás contenedores, no arranca ningún sistema (por eso arranca en alrededor de un segundo), trae la aplicación y los archivos que necesita, y lo separa el kernel que comparte.

En macOS y en Windows, Docker Desktop corre los contenedores de Linux dentro de una pequeña máquina virtual con Linux: un contenedor de Linux necesita un kernel Linux para compartir, y el de macOS o Windows no lo es.

`uname -r` adentro muestra el kernel de Debian, distinto del del host: la máquina virtual arrancó el suyo.

> **Fuente:** [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker, sección «Containers versus virtual machines», que solo se enlaza; el cuadro y el resumen son propios.

## 4. Del programa guest a la memoria real

| # | Acceso | Página → frame del guest → física del guest → frame real | Resultado |
| --- | --- | --- | --- |
| 1 | J lee 03 | 0 → 3 → 33 → 21 | real 213 |
| 2 | J escribe 17 | 1 → 7 → 77 → 18 | real 187 |
| 3 | J lee 22 | 2: en el disco de Norte | dos page faults, uno en cada nivel; al repetir, real 292 |
| 4 | J lee 41 | 4: sin asignar | excepción; decide el Linux de Norte |
| 5 | Q lee 05 | 0 → 1 → 15 → 00 | real 005 |
| 6 | Q lee 47 | 4 → 2 → 27 → 26 | real 267 |
| 7 | Q lee 57 | 5 → 3 → 37 → 18 | real 187 |
| 8 | Q lee 12 | 1: en el disco de Sur | page fault del guest; lo resuelve el Linux de Sur |

**El acceso 3, paso a paso.**

1. La página 2 de J está en el disco de Norte: page fault del guest. Lo atiende el Linux de Norte.
2. El Linux de Norte lee la página de su disco. Ese disco es un archivo del host, así que la lectura salta al hipervisor.
3. El Linux de Norte la copia en su frame del guest libre, el 5. Pero la tabla del hipervisor dice que el frame del guest 5 está en el disco del host: ahora hay un page fault para el hipervisor. El hipervisor le da el frame real 29 y su tabla queda «5 → frame real 29». El Linux de Norte no se entera.
4. El Linux de Norte anota en la tabla de J «página 2 → frame del guest 5» y se repite la instrucción: la 22 va a la física del guest 52 y a la real $29 \times 10 + 2 = 292$.

Un detalle del paso 3: el hipervisor puede no saber que el Linux de Norte va a pisar todo el frame 5, así que puede gastar tiempo trayendo del disco un contenido que nadie va a leer. Este caso no es uno de los ejemplos del libro de la bibliografía, que da el bucle ocioso y el borrado doble de páginas: es un caso propio de la misma idea, la brecha de información (*information gap*). El hipervisor sabe poco de lo que está haciendo el sistema guest. Decimos «puede no saber» porque la lectura del disco del paso 2 la emula el propio hipervisor: si esa lectura escribe directo en el frame 5, el hipervisor sí podría darse cuenta.

**El informe del host: no lo firmaría.** Los accesos 2 y 7 van a la misma dirección real, la 187: lo que J escribe en su 17, Q lo lee en su 57. Las tablas de J y de Q no tienen nada raro; el problema está en las tablas del hipervisor. La de Sur pone su frame del guest 3 en el frame real 18, y la de Norte pone ahí su frame del guest 7. Que cada máquina tenga su Linux y sus tablas no alcanza: lo que decide qué memoria real comparte cada una es la tabla del hipervisor. Había que comparar las columnas de frames reales.

**La corrección.** Darle al frame del guest 3 de Sur un frame real libre que no figure en ninguna otra tabla: el 05, el que sigue libre después de que el acceso 3 usó el 29. **Su prueba:** traducir otra vez la 57 de Q, que ahora va a la 057, y la 17 de J, que sigue yendo a la 187, y comprobar que una escritura de J en su 17 no cambia lo que Q lee en su 57.

**Lo que no demuestra.** Las tablas muestran qué memoria real puede nombrar cada máquina virtual. No muestran si el hipervisor tiene errores: escaparse de una máquina virtual aprovechando una falla del hipervisor o de su hardware virtual es una clase conocida de ataque.

> **Fuente:** la brecha de información sale del apéndice B, «Virtual Machine Monitors», de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza; el escape de una máquina virtual, de [Hipervisor](https://es.wikipedia.org/w/index.php?title=Hipervisor&oldid=176741053), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las tablas, las trazas y los cuadros son propios, y también el caso del frame 5.
