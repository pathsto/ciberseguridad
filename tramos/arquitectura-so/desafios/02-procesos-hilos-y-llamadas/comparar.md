Cada parte trae la solución de esa parte: podés leer una y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** en la parte 1 mirá la c, sin el 7316 de Windows, y la d. En la 2, la tabla y la predicción con dos procesos. Si coinciden, y la c y la d tienen su dato, los objetivos 1 y 2 quedan en «logrado». No cuentan qué comparten los hilos ni las partes 3 y 4.
-->

## 1. Quién es quién

| Pregunta | Respuesta | Dato que la decide |
| --- | --- | --- |
| a. Procesos e hilos | Linux: dos procesos, el 2390 y el 2401, con tres hilos cada uno. Windows: uno, el 7316, con tres hilos | En Linux hay dos PID distintos y `NLWP` dice 3. En Windows hay una fila, `ThreadCount` dice 3 y la lista muestra tres |
| b. Hilo principal | Linux: el 2390 y el 2401. Windows: **no se puede saber** | En Linux, el `LWP` del principal es igual al PID. En Windows cada hilo tiene su identificador, sin relación documentada con el del proceso |
| c. Quién lo lanzó | 2390: terminó. 2401: es el `bash` 2366 y sigue vivo. 7316: terminó | El 2390 tiene `PPID` 1: lo adoptó `init`. El 2366 aparece en `ps`. El 4488 de ahora es `mspaint.exe`, creado **después** que `conteo.exe`: recibió un número que quedó libre |
| d. Memoria de las dos copias | **No se puede saber.** Como mucho, 1936 + 1920 = 3856 KiB | `RSS` incluye páginas que las dos pueden compartir, como las del programa. Y se cuenta una vez por proceso, no por cada fila |
| e. Archivos abiertos en Windows | **No se puede saber** | `HandleCount` dice 91, pero un handle también puede ser de un hilo, de un proceso o de un evento |

**El objetivo 1 queda en «logrado»** si las cinco coinciden y cada una tiene su dato. Los errores más comunes son dar a `mspaint.exe` como padre, señalar el hilo 7320 porque está corriendo, o sumar las seis filas de `RSS`.

## 2. Qué le pidieron al kernel

| `read` | Hilo | Desde el byte | Recibe | Renglones | Aves | Offset después |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | A (2152) | 0 | 100 | 1 a 5 | 24 | 100 |
| 2 | B (2153) | 100 | 100 | 6 a 10 | 23 | 200 |
| 3 | A (2152) | 200 | 80 | 11 a 14 | 17 | 280 |
| 4 | B (2153) | 280 | 0 | ninguno | | 280 |
| 5 | A (2152) | 280 | 0 | ninguno | | 280 |

A suma 24 + 17 = 41 y B suma 23: lo que escribió cada uno. Se sabe que el 2152 es A porque es el que escribe «A: 41».

**Por qué no leen lo mismo.** El archivo se abrió una sola vez, así que hay un solo offset. Los hilos comparten lo que el proceso tiene abierto: el 3 es el mismo archivo abierto para los dos. Lo que lee uno corre el offset del otro. Por eso tampoco hace falta otro `openat`.

**Con dos procesos que abren cada uno el archivo.** Hay dos archivos abiertos, cada uno con su offset. Cada proceso lo lee entero: 100, 100, 80 y 0. Son **8** `read` en total, y cada proceso escribe **64**. El reparto del trabajo desaparece. Además, cada uno tiene su propia variable `total`, así que la del principal sigue en 0.

**El objetivo 2 queda en «logrado»** si coinciden la tabla y los tres datos de la predicción, y tu explicación dice que hay un solo offset compartido.

## 3. Dónde se perdió la cuenta

**El total es 64:** 41 + 23. En la corrida de Linux se perdió la suma de B.

**Un orden que termina en 41:**

| Paso | `total` | Registro de A | Registro de B |
| --- | --- | --- | --- |
| A carga | 0 | 0 | |
| B carga | 0 | 0 | 0 |
| B suma | 0 | 0 | 23 |
| B guarda | 23 | 0 | 23 |
| A suma | 23 | 41 | 23 |
| A guarda | **41** | 41 | 23 |

Hay nueve órdenes que terminan en 41. **El tuyo sirve** si cumple tres cosas:

- Están los seis pasos, y cada hilo hace los suyos en orden: carga, suma, guarda.
- A **carga antes** de que B guarde. Por eso no ve el 23.
- A **guarda después** de B. Por eso lo pisa.

Si te dio 23, el que guardó último fue B. Si te dio 64, un hilo hizo sus tres pasos antes de que el otro cargara.

**Por qué no se ve en la traza.** `strace` muestra las llamadas al sistema. Cargar, sumar y guardar son instrucciones comunes, que la CPU ejecuta en modo usuario sin pedirle nada al kernel. La traza solo deja ver el resultado: `total: 41`.

**«En Windows dio bien, así que la falla es de Linux».** No. El código es el mismo, y en los dos sistemas los hilos de un proceso comparten las variables globales. En esa corrida de Windows el orden salió bien. Los bloques también se repartieron distinto: 24 + 23 = 47 para A y 17 para B. Con otro orden, Windows también pierde una suma.

**El objetivo 3 queda en «logrado»** si tu orden cumple los tres puntos con sus valores bien anotados, y contestaste lo de la traza y lo de Windows.

## 4. El arreglo y la prueba

Tres arreglos que sirven:

1. **Que sume uno solo.** Cada hilo deja su cuenta en una variable distinta, y el principal hace `total = propias_A + propias_B` cuando los dos terminaron. Nadie más escribe `total`.
2. **Exclusión mutua.** Un hilo no puede empezar los tres pasos mientras el otro está en el medio. Tienen que quedar protegidos **los tres**: si se protege solo el guardado, los dos pueden cargar 0 igual.
3. **Un solo hilo.** Lee y suma todo. No hay con quién mezclarse. Se pierde la posibilidad de repartir el trabajo.

Si el tuyo es otro, buscá un orden que lo rompa. Preguntate: ¿puede un hilo cargar `total` y guardarlo después de que el otro lo cambió? Si puede, no sirve. Esperar un segundo entre un hilo y otro no lo impide: solo lo hace menos probable.

**Una razón que alcanza,** para el primero: «`total` se escribe una sola vez, en el hilo principal, y recién cuando A y B terminaron. Cada hilo escribe solo su variable. No hay dos guardados que se puedan pisar, en ningún orden».

**Una prueba que alcanza:** correr muchas veces `conteo` con `avistajes.txt` en los dos sistemas y comparar cada total con 64, calculado a mano. Un solo total distinto muestra que el arreglo no sirve. Si todos dan 64, no demuestra que no quede un orden malo: puede ser que no haya aparecido. De eso se ocupa la razón, no la prueba.

**El objetivo 4 queda en «logrado»** si no encontrás un orden que rompa tu arreglo, tu razón vale para todos los órdenes y tu prueba tiene las tres partes.

## Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 1 y el 2 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y volvé a hacerla otro día. En la parte 3, buscá un orden que termine en 23.
- **Si un asistente te dijo otra cosa,** pedile la columna, la línea de la traza o el orden de pasos en que se apoya, y comprobalo con esta página.

> **Fuente:** el caso, las tablas y los arreglos son propios. Que los hilos comparten los descriptores abiertos sale de [pthreads(7)](https://man7.org/linux/man-pages/man7/pthreads.7.html) y de `CLONE_FILES` en [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html). Que cada `open` crea un archivo abierto con su propio offset, de [open(2)](https://man7.org/linux/man-pages/man2/open.2.html). Las páginas de manual solo se enlazan. Que Windows reutiliza los identificadores y que conviene comparar `CreationDate`, de la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process), de Microsoft, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. La sección crítica y la exclusión mutua se vieron con el capítulo 26 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), que solo se enlaza. Los veinte órdenes posibles se recorrieron con un programa de Python.
