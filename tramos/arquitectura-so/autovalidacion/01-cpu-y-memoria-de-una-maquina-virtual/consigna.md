# Desafío 1 · Explicar cómo usa la máquina virtual la CPU y la memoria

Cubre las clases 1 a 3 y se resuelve con lo visto hasta la 3.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa la clase 1, y la 3 y la 4 usan la 2. Son para profundizar: podés saltearlas. Hacé la 2 y la 5. En la 2 no hace falta la traza: cada acceso trae su dirección. Validá con «esencial».

Un programa corto corre adentro de una máquina virtual. Lo seguís desde la instrucción hasta la memoria real, encontrás por qué la caché casi no lo ayuda, lo arreglás y decidís cuánta CPU y memoria darle a la máquina. Después validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 1 a 3. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hace falta tener una máquina virtual ni instalar nada.
- **Cuánto lleva.** Entre una hora y media y dos horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 4 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio, con el modelo decimal de las clases. En una notebook corre la máquina virtual **Cumbre**, con Debian. Adentro, un programa suma los kilos de vidrio que llegan a un centro de reciclado: entra un número por bolsa y un 0 para terminar, y sale el total.

| Dirección | Contenido | Nombre |
| --- | --- | --- |
| 00 | 901 | INP |
| 01 | 705 | BRZ 05 |
| 02 | 132 | ADD 32 |
| 03 | 332 | STA 32 |
| 04 | 600 | BRA 00 |
| 05 | 532 | LDA 32 |
| 06 | 902 | OUT |
| 07 | 000 | HLT |
| 32 | 000 | dato: el total |

Son direcciones **virtuales**. Las instrucciones son las de la clase 1: INP pisa el acumulador con lo que entra, ADD le suma lo que hay en esa dirección, STA lo guarda ahí, LDA lo trae, BRZ salta si el acumulador vale 0 y BRA salta siempre.

**La tabla del programa,** que arma el Debian de Cumbre. L es leer, E es escribir y X es ejecutar.

| Página | Frame del guest | Permisos |
| --- | --- | --- |
| 0 | 6 | L X |
| 1 | en el disco de Cumbre | L E |
| 2 | sin asignar | |
| 3 | 4 | L E |
| 4 a 9 | sin asignar | |

**La tabla de Cumbre,** que arma el hipervisor. Frame del guest → frame real: 0 → 11; 1 → 08; 2 → 26; 3 → 19; 4 → en el disco del host; 5 → 02; 6 → 15; 7 → 20.

Si el Debian de Cumbre necesita un frame del guest, usa el 5, que está libre. Si el hipervisor necesita un frame real, usa el 23, que también está libre.

**Las reglas.** Las páginas y los frames son de 10 lugares. La primera cifra de una dirección virtual es la página y la segunda, el offset. La física del guest es frame del guest × 10 + offset, y la real, frame real × 10 + offset.

**La caché.** Tiene 10 líneas y trabaja con la dirección **real**: cada una va a la línea de su última cifra. Buscar una instrucción es un acceso; leer o escribir un dato es otro. Mirar la caché cuesta 2 ciclos, siempre. Un miss suma 60.

## Qué hay que hacer

**1. Seguir la CPU.** Entran **40, 25 y 0**, en ese orden. Hacé la traza completa hasta HLT: una fila por instrucción, con el PC al empezar, la instrucción, el acumulador después, la memoria que cambia y el PC al terminar. Anotá la salida.

**2. Llegar a la memoria real.** Para cada acceso, escribí la física del guest, la dirección real y quién interviene: **nadie** (alcanza con la CPU y su MMU), **el Debian de Cumbre** o **el hipervisor**. Si hay una excepción y el acceso no se hace, decí por qué. Van en este orden, y lo que se trae a la memoria queda ahí para los siguientes.

- a. Buscar la instrucción de la 03.
- b. Leer la 32, por primera vez.
- c. Escribir en la 32.
- d. Leer la 14.
- e. Escribir en la 07.
- f. Leer la 45.

**3. Contar lo que hace la caché.** El programa vuelve a arrancar desde cero, con las mismas tres entradas. Las páginas 0 y 3 ya están en la memoria, el total vuelve a valer 0 y la caché empieza **vacía**.

- Listá todos los accesos en orden, con su dirección real y si es hit o miss.
- Calculá el tiempo medio de acceso.
- **Antes de hacer otra traza,** predecí cuántos accesos y cuántos misses hay si entran **50 números distintos de 0** y después el 0. Explicá de dónde sale cada cuenta.

**4. Arreglar el choque.** Podés mover el total a **otra dirección de la página 3** y cambiar solo lo que haga falta para que el programa siga sumando bien. El resto de la página 3 está libre. Tiene que cumplirse esto: con más números, **la cantidad de misses no crece**.

- Escribí la dirección que elegís y cada instrucción que cambia, con su contenido nuevo.
- Decí cuántos misses hay con las tres entradas y cuántos con los 50 números y el 0.
- Alguien propone otra cosa: «Dejá el programa como está. Que el hipervisor ponga el total en otro frame real y el choque desaparece». ¿Funciona? Explicalo con la cuenta.
- Otra persona propone mover el total a la 08, que está vacía. ¿Qué pasa?

**5. Repartir la notebook.** Tiene **8 núcleos físicos, sin hyperthreading** (8 hilos en total), y **12 GB** de memoria. Van a correr **dos** máquinas virtuales a la vez, Cumbre y Mirador, las dos con Debian sin escritorio. Los programas de la notebook usan **5 GB** y tienen que seguir andando.

Las reglas que valen acá: el manual de VirtualBox pide no asignarle a una máquina virtual más de la mitad de los hilos del host, ni más CPU que núcleos físicos. La guía de Debian pide 512 MB como mínimo y recomienda 1 GB.

- Alguien propone 8 CPU y 5 GB para cada una: «10 GB entran en 12». Decí qué está mal, con las cuentas.
- Escribí tu reparto: CPU y memoria de cada una, y cuánto le queda al host.
- Con tu reparto, ¿qué van a mostrar adentro de Cumbre `nproc` y el total de `free -m`?
- ¿Quién ejecuta el ADD del programa? ¿Y qué pasa cuando el Debian de Cumbre escribe en su disco? Una o dos frases para cada una.

## Qué tenés que lograr

1. **Tu traza sigue la CPU.** Están todas las filas, en orden, con el acumulador, la memoria y cada salto.
2. **Tus direcciones llegan a la memoria real.** Pasan por las dos tablas, y decís quién interviene en cada acceso y por qué.
3. **Tu cuenta de la caché es exacta.** También la predicción para 50 números, con su razón.
4. **Tu arreglo funciona y sabés por qué.** Los misses dejan de crecer, el total sigue bien y las otras dos propuestas quedan contestadas.
5. **Tu reparto sale de las cuentas.** Respeta las reglas, deja andar al host y explicás qué se ve y quién ejecuta qué adentro.

## Qué entregás

Un solo texto con las cinco partes numeradas. Las tablas pueden ir con una fila por renglón y comas: `00, 901, 40, , 01`.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cinco partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, saltearse un acceso o aprobar de más. No le creas sin mirar:

- **Una fila de la traza** la comprobás con la tabla de instrucciones de la clase 1 y la fila de arriba.
- **Una dirección real** la comprobás con las dos tablas: el offset tiene que ser el mismo en los tres números.
- **Un hit o un miss** lo comprobás buscando el último acceso anterior a esa línea. Es hit solo si fue a la misma dirección real.
- **Tu reparto** lo comprobás sumando: las dos máquinas virtuales más los 5 GB no pasan de 12.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las tablas completas, qué direcciones sirven y cómo decidir si tu reparto alcanza. Con eso podés cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cinco objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **La traza no termina.** Después de un salto que se toma, la fila siguiente es la de la dirección del salto. Volvé a la [lectura 1 de la clase 1](../../clases/01-que-ejecuta-la-cpu/lectura-1.md).
- **No sabés quién interviene.** Preguntate en cuál de las dos tablas falta el dato. Cada tabla tiene un solo dueño. Volvé a la [lectura 2 de la clase 3](../../clases/03-maquina-virtual-propia/lectura-2.md).
- **No te cierra la cuenta de accesos.** ADD, STA y LDA hacen dos: buscar la instrucción y usar el dato. Volvé a la [lectura 1 de la clase 2](../../clases/02-cache-y-memoria-virtual/lectura-1.md).
- **No ves qué crece con 50 números.** Compará tu primera vuelta con la segunda: los misses de la segunda son los que se repiten.
- **No sabés cuánta memoria asignar.** Empezá por lo que el host no puede ceder. Volvé a la [lectura 3 de la clase 3](../../clases/03-maquina-virtual-propia/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, el programa y las tablas son propios. La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y programa propios. Las reglas para asignar salen del manual de VirtualBox, en inglés, de Oracle: [«Creating a New Virtual Machine»](https://www.virtualbox.org/manual/topics/create-vm.html) y [«Processor Tab»](https://www.virtualbox.org/manual/topics/BasicConcepts.html). Los mínimos, de la [guía de instalación de Debian](https://www.debian.org/releases/stable/amd64/ch03s04.es.html), §3.4. Los dos solo se enlazan. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
