Cada parte trae la solución de esa parte: podés leer una y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** te alcanza con las partes 2 y 5.
-->

## 1. La traza

| PC al empezar | Instrucción | Acumulador después | Memoria que cambia | PC al terminar |
| --- | --- | --- | --- | --- |
| 00 | 901 INP | 40 | | 01 |
| 01 | 705 BRZ 05 | 40 | | 02 |
| 02 | 132 ADD 32 | 40 | | 03 |
| 03 | 332 STA 32 | 40 | la 32 pasa a 40 | 04 |
| 04 | 600 BRA 00 | 40 | | 00 |
| 00 | 901 INP | 25 | | 01 |
| 01 | 705 BRZ 05 | 25 | | 02 |
| 02 | 132 ADD 32 | 65 | | 03 |
| 03 | 332 STA 32 | 65 | la 32 pasa a 65 | 04 |
| 04 | 600 BRA 00 | 65 | | 00 |
| 00 | 901 INP | 0 | | 01 |
| 01 | 705 BRZ 05 | 0 | | 05 |
| 05 | 532 LDA 32 | 65 | | 06 |
| 06 | 902 OUT | 65 | | 07 |
| 07 | 000 HLT | 65 | | 08 |

Son 15 instrucciones y sale **65**.

**El objetivo 1 queda en «logrado»** si están las quince filas y tus números coinciden. Si dejaste el último PC vacío porque la máquina ya paró, vale.

## 2. Las direcciones

| Acceso | Física del guest | Real | Quién interviene |
| --- | --- | --- | --- |
| a. Buscar la 03 | 63 | 153 | Nadie. Las dos tablas tienen el dato y la página se puede ejecutar |
| b. Leer la 32, primera vez | 42 | 232 | **El hipervisor.** El frame del guest 4 está en el disco del host. Lo trae al frame real 23 |
| c. Escribir en la 32 | 42 | 232 | Nadie. Ya está en la memoria y la página se puede escribir |
| d. Leer la 14 | 54 | 024 | **El Debian de Cumbre.** Falta en su tabla. Trae la página de su disco al frame del guest 5, que es el frame real 02 |
| e. Escribir en la 07 | | | No se hace: la página 0 no tiene permiso de escribir. Hay una excepción, que atiende el Debian de Cumbre |
| f. Leer la 45 | | | No se hace: la página 4 está sin asignar. Hay una excepción, que atiende el Debian de Cumbre |

**Cómo se distinguen b y d.** En la b, el Debian de Cumbre no se entera: su tabla dice que la página está en la memoria. En la d, la que no la tiene es su propia tabla. Para traerla lee su disco, y ese disco es un archivo del host: ahí también pasa por el hipervisor. Si lo anotaste, está bien.

**El objetivo 2 queda en «logrado»** si las cuatro direcciones reales coinciden, y dijiste quién interviene en los seis accesos con una razón que nombra la tabla o el permiso.

## 3. La caché

| # | Acceso | Real | Resultado | | # | Acceso | Real | Resultado |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | buscar 00 | 150 | miss | | 11 | leer 32 | 232 | **miss** |
| 2 | buscar 01 | 151 | miss | | 12 | buscar 03 | 153 | hit |
| 3 | buscar 02 | 152 | miss | | 13 | escribir 32 | 232 | hit |
| 4 | leer 32 | 232 | miss | | 14 | buscar 04 | 154 | hit |
| 5 | buscar 03 | 153 | miss | | 15 | buscar 00 | 150 | hit |
| 6 | escribir 32 | 232 | hit | | 16 | buscar 01 | 151 | hit |
| 7 | buscar 04 | 154 | miss | | 17 | buscar 05 | 155 | miss |
| 8 | buscar 00 | 150 | hit | | 18 | leer 32 | 232 | hit |
| 9 | buscar 01 | 151 | hit | | 19 | buscar 06 | 156 | miss |
| 10 | buscar 02 | 152 | **miss** | | 20 | buscar 07 | 157 | miss |

Son **20 accesos y 11 misses**. Tiempo medio: 2 + 60 × 11 / 20 = **35 ciclos**.

La 152 y la 232 terminan en 2: comparten la línea 2 y se echan en cada vuelta.

**Con 50 números y el 0: 356 accesos y 107 misses.**

- **Accesos.** Cada número da una vuelta de 7: cinco instrucciones y dos usos del total. El final son 6: buscar 00, 01, 05, 06 y 07, y leer el total. 7 × 50 + 6 = 356.
- **Misses.** La primera vuelta tiene 6. Cada una de las 49 siguientes tiene 2, los del choque. El final agrega 3: la 155, la 156 y la 157. 6 + 2 × 49 + 3 = 107.

El tiempo medio queda en unos 20 ciclos. Más vueltas no lo llevan cerca de 2, porque el choque se repite en todas.

**El objetivo 3 queda en «logrado»** si coinciden los veinte accesos, el tiempo medio y los dos números de la predicción, y tu razón separa lo que se repite de lo que pasa una sola vez.

## 4. El arreglo

El total tiene que ir a una línea que la vuelta no use. La vuelta usa las líneas 0 a 4. **Sirven cinco direcciones:**

| Total en | ¿Sirve? | Misses con 40, 25 y 0 | Misses con 50 números y 0 |
| --- | --- | --- | --- |
| 30 o 31 | No | 13 | 109 |
| 32 (original) | No | 11 | 107 |
| 33 o 34 | No | 12 | 108 |
| **35** | Sí | 10 | 10 |
| **36, 37, 38 o 39** | Sí | 9 | 9 |

Con la 35 hay uno más: al final, buscar la 05 echa al total justo antes de leerlo. Pasa una sola vez, así que no crece.

**Qué cambia.** Las tres instrucciones que usan esa dirección. Si elegiste la 38: la 02 pasa a 138, la 03 a 338 y la 05 a 538. Con otra dirección, las dos últimas cifras son las de la tuya. Si te olvidaste de la 05, el programa suma bien y muestra otra cosa.

**«Que el hipervisor lo ponga en otro frame real».** No funciona. La línea es la última cifra de la dirección real, y esa cifra es el offset. El offset pasa igual por las dos tablas. En el frame 29, por ejemplo, el total iría a la 292: otra vez la línea 2.

**«Moverlo a la 08».** La 08 está en la página 0, que se puede leer y ejecutar, pero no escribir. El primer STA 08 da una excepción. El permiso está para que nadie pise el código.

**El objetivo 4 queda en «logrado»** si tu dirección está entre las cinco, cambiaste las tres instrucciones, tus misses son los de la tabla y contestaste las dos propuestas con su razón.

## 5. El reparto

**La propuesta tiene dos fallas.**

- **CPU.** La mitad de 8 hilos son 4, y hay 8 núcleos físicos. Mandan los 4: con 8 para cada una se pasa de la primera regla.
- **Memoria.** 5 + 5 = 10 GB, y 12 − 10 = 2 GB para un host que usa 5. Le faltan 3: va a pasar el tiempo moviendo memoria al disco. Que 10 entre en 12 no alcanza.

**Tu reparto sirve** si cumple todo esto:

- Cada máquina virtual tiene de 1 a 4 CPU.
- Cada una tiene por lo menos 512 MB, y mejor 1 GB o más.
- Entre las dos no pasan de 7 GB, así que al host le quedan 5 o más.

Por ejemplo, 2 CPU y 2 GB para cada una dejan 8 GB para el host. También vale 4 CPU y 4 GB para Cumbre, y 2 CPU y 2 GB para Mirador: quedan 6.

**Qué se ve adentro de Cumbre.** `nproc` muestra las CPU que le asignaste. El total de `free -m` da algo menos que la memoria asignada, porque no cuenta lo que se reserva el kernel.

**Quién ejecuta qué.** El ADD lo ejecuta la CPU real, directo: es una instrucción común. Cuando el Debian de Cumbre escribe en su disco, la CPU salta al hipervisor, que hace la escritura en un archivo del host y le devuelve el control.

**El objetivo 5 queda en «logrado»** si encontraste las dos fallas con sus cuentas, tu reparto cumple los tres puntos y contestaste las cuatro cosas de adentro.

## Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cinco objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cinco en la completa, y el 2 y el 5 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y volvé a hacerla otro día con el total en la 33.
- **Si un asistente te dijo otra cosa,** pedile el número de acceso o la fila, y seguilo con esta página. Si tu cuenta coincide con la de acá, se equivocó el asistente.

> **Fuente:** el programa, las tablas y las cuentas son propios. Las trazas se comprobaron con un programa de Python que sigue las reglas del caso. Que la memoria de la máquina virtual deja de estar disponible para el host y las reglas para la CPU salen del [manual de VirtualBox](https://www.virtualbox.org/manual/topics/create-vm.html), de Oracle, en inglés, y los mínimos, de la [guía de instalación de Debian](https://www.debian.org/releases/stable/amd64/ch03s04.es.html), §3.4; los dos solo se enlazan.
