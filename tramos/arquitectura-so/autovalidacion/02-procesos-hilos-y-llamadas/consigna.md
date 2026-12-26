# Desafío 2 · Relacionar procesos, hilos y llamadas al sistema en Linux y Windows

Cubre las clases 4 a 7 y se resuelve con lo visto hasta la 7.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Los hilos usan la clase 5, y Windows, la 6. Son para profundizar: podés saltear 1a, 1b, 1e, qué comparten los hilos y las partes 3 y 4. Hacé 1c y 1d solo con Linux, la tabla de los `read` y la predicción con dos procesos. Validá con «esencial».

Un programa corre en Linux y en Windows, y a veces da mal el total. Con salidas guardadas de los dos sistemas, reconstruís qué procesos e hilos hay, qué le pidieron al kernel y dónde se perdió la cuenta. Después validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 4 a 7 y las páginas que enlazan. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. **No hace falta Linux ni Windows:** todas las salidas están acá.
- **Cuánto lleva.** Alrededor de una hora y tres cuartos. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 8 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un grupo de observación de aves anota en un archivo lo que ve cada diez minutos. `conteo`, un programa propio, suma cuántas aves hubo. El mismo código está compilado para Linux y para Windows, y hace esto:

```text
hilo principal:
    abre el archivo, una sola vez
    crea los hilos A y B, y espera a que terminen los dos
    escribe "total: " y el valor de total

A y B, cada uno por su lado:
    propias = 0                      (variable local)
    repite:
        lee hasta 100 bytes del archivo que abrió el principal
        si vinieron 0 bytes, deja de repetir
        propias = propias + las aves de los renglones que leyó
    escribe su nombre y propias
    total = total + propias          (total es global y empieza en 0)
```

`total = total + propias` son tres instrucciones de la CPU: **cargar** `total` en un registro, **sumarle** `propias` y **guardar** el registro en `total`.

El archivo es `avistajes.txt`. Tiene 14 renglones de 20 bytes cada uno, contando el fin de línea: 280 bytes.

```text
07:00 tero       04
07:10 garza      07
07:20 hornero    02
07:30 cotorra    08
07:40 tero       03
07:50 benteveo   06
08:00 garza      01
08:10 chimango   09
08:20 cotorra    05
08:30 hornero    02
08:40 tero       03
08:50 cotorra    06
09:00 garza      01
09:10 benteveo   07
```

**Las salidas están preparadas:** las escribimos para el caso, a partir de la documentación. No salen de máquinas que hayamos corrido.

### Una corrida en Linux, con `strace`

Sin las líneas del cargador, y con las opciones de `clone3` recortadas:

```text
$ strace -f -e trace=openat,clone3,read,write ./conteo avistajes.txt
openat(AT_FDCWD, "avistajes.txt", O_RDONLY) = 3
clone3({flags=CLONE_VM|CLONE_FILES|CLONE_THREAD|..., ...}, 88) = 2152
clone3({flags=CLONE_VM|CLONE_FILES|CLONE_THREAD|..., ...}, 88) = 2153
[pid 2152] read(3, "07:00 tero       04\n07:10 garza "..., 100) = 100
[pid 2153] read(3, "07:50 benteveo   06\n08:00 garza "..., 100) = 100
[pid 2152] read(3, "08:40 tero       03\n08:50 cotorr"..., 100) = 80
[pid 2153] read(3, "", 100) = 0
[pid 2153] write(1, "B: 23\n", 6) = 6
[pid 2152] read(3, "", 100) = 0
[pid 2152] write(1, "A: 41\n", 6) = 6
[pid 2151] write(1, "total: 41\n", 10) = 10
```

`CLONE_FILES` quiere decir que el hilo nuevo usa la misma tabla de descriptores que quien lo creó.

### Una corrida en Windows, con el mismo archivo

```text
PS> .\conteo.exe avistajes.txt
A: 47
B: 17
total: 64
```

### Otra noche, los dos sistemas mientras cuentan archivos grandes

Acá cada `conteo` se lanzó desde una terminal o desde un script, nunca al arrancar la máquina.

En Linux:

```text
$ ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd -C conteo
    PID    PPID     LWP NLWP STAT   RSS CMD
   2390       1    2390    3 Sl    1936 ./conteo invierno.txt
   2390       1    2392    3 Rl    1936 ./conteo invierno.txt
   2390       1    2393    3 Dl    1936 ./conteo invierno.txt
   2401    2366    2401    3 Sl    1920 ./conteo otono.txt
   2401    2366    2404    3 Dl    1920 ./conteo otono.txt
   2401    2366    2405    3 Rl    1920 ./conteo otono.txt
$ ps -o pid,ppid,cmd -p 2366
    PID    PPID CMD
   2366    2360 bash
```

En Windows, con las fechas como año-mes-día:

```text
PS> Get-CimInstance Win32_Process -Filter "Name='conteo.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, CreationDate

ProcessId ParentProcessId ThreadCount HandleCount CreationDate
--------- --------------- ----------- ----------- ------------
     7316            4488           3          91 2026-12-03 21:40:12

PS> (Get-Process -Id 7316).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
5076        Wait
7320     Running
8844        Wait

PS> Get-CimInstance Win32_Process -Filter "ProcessId=4488" |
>>   Format-Table ProcessId, Name, CreationDate

ProcessId Name        CreationDate
--------- ----        ------------
     4488 mspaint.exe 2026-12-03 22:05:31
```

## Qué hay que hacer

**1. Quién es quién.** Usá los listados de la otra noche. Contestá cada pregunta con el dato que la decide. Si con esto **no se puede saber**, decilo y explicá qué falta o por qué.

- a. ¿Cuántos procesos `conteo` hay en cada sistema, y cuántos hilos tiene cada uno?
- b. ¿Cuál es el hilo principal de cada proceso?
- c. ¿Qué pasó con el proceso que lanzó a cada `conteo`? Son tres casos.
- d. ¿Cuánta memoria física ocupan juntas las dos copias de Linux?
- e. ¿Cuántos archivos tiene abiertos `conteo.exe`?

**2. Qué le pidieron al kernel.** Usá la traza.

- Hacé una tabla con los cinco `read`, en orden: qué hilo, desde qué byte lee, cuántos bytes recibe, qué renglones le tocan y dónde queda el offset.
- Los dos hilos usan el descriptor 3 y piden lo mismo. ¿Por qué no leen lo mismo? ¿Y por qué no hay ningún `openat` de los hilos?
- Alguien cambia el programa: en lugar de dos hilos, el principal crea **dos procesos**, y cada uno abre `avistajes.txt` por su cuenta y hace lo mismo que antes hacía un hilo. Predecí cuántos `read` hay en total sobre el archivo, qué devuelve cada uno y qué número escribe cada proceso.

**3. Dónde se perdió la cuenta.**

- ¿Qué total corresponde a `avistajes.txt`? ¿Qué se perdió en la corrida de Linux?
- Escribí **un orden** de los seis pasos (A carga, A suma, A guarda, B carga, B suma, B guarda) que termine en el 41 de la traza. Anotá cuánto vale `total` y el registro del que corre después de cada paso.
- ¿Por qué esos seis pasos no aparecen en la traza?
- Alguien concluye: «En Windows dio bien, así que la falla es de Linux». Contestale.

**4. El arreglo y la prueba.**

- Proponé un cambio en el programa que dé siempre el total correcto. Alcanza con palabras o con pseudocódigo como el del caso.
- Explicá por qué con tu cambio **ningún orden** pierde una suma. «Lo corrí muchas veces» no es una razón.
- Decí qué prueba harías, qué resultado te mostraría que el arreglo no sirve y qué no demuestra la prueba si sale bien.

## Qué tenés que lograr

1. **Leés los listados sin inventar.** Las cinco respuestas tienen su dato, y las que no se pueden saber están dichas.
2. **Seguís las llamadas.** La tabla de los `read` está bien, explicás qué comparten los hilos y predecís qué pasa con dos procesos.
3. **Encontrás la falla.** Tu orden termina en 41, explicás qué no muestra la traza y contestás la conclusión sobre Windows.
4. **Tu arreglo sirve en cualquier orden,** con su razón y una prueba que dice hasta dónde llega.

## Qué entregás

Un solo texto con las cuatro partes numeradas. Las tablas pueden ir con una fila por renglón y comas.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*, que conserva los espacios de las salidas. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede leer mal una columna, dar por sabido algo que el listado no dice o aprobar de más. No le creas sin mirar:

- **Un dato de los listados** lo comprobás en la columna que nombra. Si no puede señalar la columna, desconfiá.
- **Una suma de aves** la comprobás con los renglones de `avistajes.txt`.
- **Tu orden de pasos** lo comprobás en papel, con tres casilleros: `total`, el registro de A y el registro de B.
- **Si dice que tu arreglo falla,** pedile el orden exacto de pasos y seguilo. Si dice que anda, pedile por qué ningún orden lo rompe.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las respuestas con su dato, la tabla de los `read`, cómo comprobar tu orden y tres arreglos que sirven. Con eso podés cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés si una fila es un proceso o un hilo.** Mirá qué columna se repite y cuál no. Volvé a la [lectura 1 de la clase 6](../../clases/06-procesos-en-windows-y-linux/lectura-1.md).
- **El padre de Windows no te cierra.** Compará las dos fechas de creación. Volvé a la [lectura 2 de la clase 6](../../clases/06-procesos-en-windows-y-linux/lectura-2.md).
- **No sabés desde qué byte lee cada `read`.** El offset arranca en 0 y avanza con lo que se lee. Volvé a la [lectura 2 de la clase 7](../../clases/07-llamadas-al-sistema/lectura-2.md).
- **Tu orden da 64 o 23.** Fijate quién guarda último y qué había cargado. Volvé a la [lectura 2 de la clase 5](../../clases/05-que-comparten-los-hilos/lectura-2.md).
- **No se te ocurre un arreglo.** El problema aparece porque dos hilos escriben la misma variable. ¿Hace falta que la escriban los dos? ¿Hace falta que puedan hacerlo a la vez?
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, el programa, el archivo y las salidas son propios. La forma de las salidas sigue las páginas de manual [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html) y [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html), que solo se enlazan, y la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process), de Microsoft, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
