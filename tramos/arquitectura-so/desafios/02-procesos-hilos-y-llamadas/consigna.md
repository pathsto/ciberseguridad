Un programa corre en Linux y en Windows, y a veces da mal el total. Con salidas guardadas de los dos sistemas, reconstruís qué procesos e hilos hay, qué le pidieron al kernel y dónde se perdió la cuenta.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Los hilos usan la clase 5, y Windows, la 6. Son para profundizar: podés saltear 1a, 1b, 1e, qué comparten los hilos y las partes 3 y 4. Hacé 1c y 1d solo con Linux, la tabla de los `read` y la predicción con dos procesos.
-->

- **Ayuda permitida: documentación.** Valen las clases 4 a 7 y las páginas que enlazan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. **No hace falta Linux ni Windows:** todas las salidas están acá.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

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

## Qué entregás

Un solo texto con las cuatro partes numeradas. Las tablas pueden ir con una fila por renglón y comas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las respuestas con su dato, la tabla de los `read`, cómo comprobar tu orden y tres arreglos que sirven.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un dato de los listados:** nombrá la columna que lo dice.
   - **Una suma de aves:** usá los renglones de `avistajes.txt`.
   - **Tu orden de pasos:** seguilo en papel, con tres casilleros: `total`, el registro de A y el registro de B.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan solo los objetivos 1 y 2, con lo que hiciste de cada uno.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial van 1c y 1d de Linux, la tabla y la predicción.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal una columna, dar por sabido algo que el listado no dice o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile la columna o la línea de la traza que usó para decidir. Hacelo también cuando diga «logrado». Si no la puede señalar, desconfiá.
- **Si dice que tu arreglo falla,** pedile el orden exacto de pasos y seguilo. Si dice que anda, pedile por qué ningún orden lo rompe.
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés si una fila es un proceso o un hilo.** Mirá qué columna se repite y cuál no. Volvé a la [lectura 1 de la clase 6](../../clases/06-procesos-en-windows-y-linux/lectura-1.md).
- **El padre de Windows no te cierra.** Compará las dos fechas de creación. Volvé a la [lectura 2 de la clase 6](../../clases/06-procesos-en-windows-y-linux/lectura-2.md).
- **No sabés desde qué byte lee cada `read`.** El offset arranca en 0 y avanza con lo que se lee. Volvé a la [lectura 2 de la clase 7](../../clases/07-llamadas-al-sistema/lectura-2.md).
- **Tu orden da 64 o 23.** Fijate quién guarda último y qué había cargado. Volvé a la [lectura 2 de la clase 5](../../clases/05-que-comparten-los-hilos/lectura-2.md).
- **No se te ocurre un arreglo.** El problema aparece porque dos hilos escriben la misma variable. ¿Hace falta que la escriban los dos? ¿Hace falta que puedan hacerlo a la vez?
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, el programa, el archivo y las salidas son propios. La forma de las salidas sigue las páginas de manual [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html) y [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html), que solo se enlazan, y la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process), de Microsoft, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
