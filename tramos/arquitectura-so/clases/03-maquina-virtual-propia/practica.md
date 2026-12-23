# Tu máquina virtual, de punta a punta

**Ayuda permitida: documentación** en los tramos 1 a 3: los manuales de VirtualBox y de Debian, el texto de Docker y las páginas de manual. En el tramo 4, **sin ayuda**: papel, lápiz y las reglas de la clase. Todo es gratis y sin cuenta: el paquete base de VirtualBox (licencia GPL 3, sin el «Extension Pack») y Debian se bajan de sus sitios.

**Antes de comprobar** escribí qué esperás: qué muestra un comando, qué dirección real sale, quién resuelve un page fault. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo de los tramos 1 y 2 es el comienzo del registro del servidor del tramo: guardalo.

## 1. Tu host, antes de instalar (25 min)

1. Anotá de tu computadora: sistema operativo, arquitectura de la CPU (x86_64, también llamada amd64, o Arm64), núcleos físicos, hilos (procesadores lógicos), memoria total, memoria libre con lo que usás normalmente abierto y espacio libre en disco. Dónde mirarlo: en Linux, `lscpu` (líneas «Architecture», «CPU(s)», «Core(s) per socket» y «Thread(s) per core»), `free -h` y `df -h ~`. En macOS, el menú Apple, «Acerca de esta Mac», y en la Terminal `uname -m` y `sysctl -n hw.physicalcpu hw.logicalcpu hw.memsize`. En Windows, el Administrador de tareas, pestaña «Rendimiento», en CPU y en Memoria. Guardá la salida o una captura.
2. Con las dos reglas del manual de VirtualBox, calculá el máximo de CPU virtuales. Si dan distinto, explicá por qué y cuál seguís.
3. Con tu memoria libre y lo que pide Debian sin escritorio, decidí la memoria base y escribí cuánto le queda al host mientras corre la máquina virtual.
4. Elegí la imagen de Debian: amd64 si tu CPU es x86_64, arm64 si es Arm64. Explicá con lo de la primera lectura por qué la otra no sirve en VirtualBox. Ojo: según «Host and Guest Combinations» del manual, en Arm VirtualBox 7.2 solo corre en macOS con procesador Apple y, como función experimental, en Windows 11; en Linux sobre Arm no corre, así que el tramo 2 lo hacés en otra computadora. Además, la tabla de sistemas guest del manual llega hasta Debian 12: Debian 13 no figura, así que anotá cualquier diferencia que encuentres al instalarlo.
5. **Antes de instalar**, escribí qué esperás que muestren adentro de la máquina virtual `nproc`, el total de `free -m` y `systemd-detect-virt`.

**Para retomar:** dejá juntos los datos del host, las cuentas, la asignación elegida y las tres predicciones.

## 2. Debian en VirtualBox (65 min)

1. Instalá VirtualBox desde [virtualbox.org](https://www.virtualbox.org/wiki/Downloads). Bajá la imagen de instalación por red (*netinst*) de [debian.org](https://www.debian.org/distrib/netinst), de tu arquitectura; la instalación necesita conexión.
2. Creá la máquina virtual con la CPU y la memoria que decidiste y un disco de al menos 4 GB, siguiendo si hace falta «Creating a New Virtual Machine» del [manual de VirtualBox](https://www.virtualbox.org/manual/topics/create-vm.html). Si avisa que la virtualización por hardware no está disponible, anotá el mensaje: suele activarse en el firmware (UEFI o BIOS).
3. Instalá Debian sin entorno de escritorio. Anotá cada decisión: nombre de la máquina, usuario, particiones, programas marcados.
4. Ya adentro, corré `nproc`, `free -m`, `systemd-detect-virt` y `uname -m`, y copiá las salidas. Compará con tus predicciones del tramo 1. Explicá en particular la diferencia entre el total de `free -m` y la memoria base que asignaste.
5. Mirá en el host la memoria libre con la máquina virtual apagada y encendida, con lo mismo abierto. **Antes**, anotá cuánto esperás que baje.
6. Apagá la máquina virtual (`sudo poweroff` o `systemctl poweroff`). En «Configuración», «Sistema», cambiá la cantidad de CPU. **Antes de arrancar**, anotá qué mostrará `nproc`. Comprobalo y volvé a dejarla como la decidiste.

Si tu computadora no puede correr una máquina virtual, hacé este tramo en otra a la que tengas acceso y seguí mientras con los tramos 3 y 4.

**Para retomar:** dejá la máquina virtual apagada y guardá las salidas, las capturas y el registro de la instalación.

## 3. Qué se virtualiza (30 min)

Los contenedores se estudian en la clase 10. **Antes de leer**, escribí qué creés que tiene propio un contenedor y qué comparte con el host.

1. Leé «Containers versus virtual machines» en [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker, en inglés.
2. Armá un cuadro con dos filas, máquina virtual y contenedor, y cinco columnas: qué kernel usa, qué arranca al empezar, qué trae adentro, qué la separa de las demás y qué separación es más fuerte, según el texto.
3. Según el texto, ¿dónde corren los contenedores de Linux de Docker Desktop en macOS y en Windows? Explicá por qué con lo que viste en esta clase.
4. Tu máquina virtual, ¿usa el kernel de tu host o uno propio? **Antes de comprobarlo**, anotá qué esperás. Corré `uname -r` adentro y, si tu host es Linux o macOS, también en el host. Si es Windows, alcanza con la salida de adentro: el kernel de Windows no es Linux, así que la máquina virtual no puede estar usando el del host.

**Para retomar:** guardá el cuadro, la respuesta sobre Docker Desktop y las dos salidas de `uname -r`.

## 4. Del programa guest a la memoria real (40 min)

En papel, con el modelo de la clase: páginas de 10, la primera cifra es la página, y la memoria real del host tiene 30 frames, del 00 al 29. En el host corren dos máquinas virtuales ficticias. Norte es la de la lectura, con 10 frames del guest (0 a 9), y su programa J. Sur es más chica: 5 frames del guest (0 a 4), y en ella corre el programa Q.

Tablas de los programas, que arma cada sistema guest:

- **J** (Linux de Norte): página 0 → frame del guest 3; 1 → frame del guest 7; 2 → en el disco de Norte; 3 a 9 sin asignar.
- **Q** (Linux de Sur): página 0 → frame del guest 1; 1 → en el disco de Sur; 4 → frame del guest 2; 5 → frame del guest 3; las demás sin asignar.

Tablas del hipervisor, frame del guest → frame real:

- **Norte** (la de la lectura): 0 → 04; 1 → 09; 2 → 13; 3 → 21; 4 → 02; 5 → en el disco del host; 6 → 16; 7 → 18; 8 → 27; 9 → 12.
- **Sur**: 0 → 25; 1 → 00; 2 → 26; 3 → 18; 4 → 07.

El frame del guest 5 de Norte quedó libre: el programa que lo usaba terminó. Si el Linux de Norte necesita un frame del guest, usa ese. Los frames reales 29 y 05 están libres: si el hipervisor necesita uno, usa primero el 29.

1. Antes de traducir, marcá qué accesos creés que terminan en un page fault o una excepción, y quién lo resuelve: el sistema guest o el hipervisor.
2. Para cada acceso, anotá la página, el frame del guest, la física del guest, el frame real y la dirección real, o quién resuelve el page fault. Si el page fault se resuelve, anotá cómo quedan las tablas y la dirección real al repetir la instrucción. En el 8 alcanza con decir quién lo resuelve.

   Los accesos: (1) J lee 03; (2) J escribe en 17; (3) J lee 22; (4) J lee 41; (5) Q lee 05; (6) Q lee 47; (7) Q lee 57; (8) Q lee 12.

3. Compará los accesos 2 y 7.

**El informe del host.** Quien administra el host escribió: «Norte y Sur están aisladas: cada una tiene su propio Linux y sus propias tablas de páginas, así que nada de lo que haga un programa de Sur puede tocar la memoria de Norte». Decidí si lo firmarías. Entregá tu decisión con la evidencia de las tablas, la corrección que harías y la prueba que muestra la diferencia.

**Para retomar:** guardá la tabla de traducciones y tu dictamen antes de abrir la solución.
