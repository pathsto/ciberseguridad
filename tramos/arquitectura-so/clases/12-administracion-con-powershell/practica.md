# Una función para consultar procesos

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de la clase, las páginas de Microsoft Learn enlazadas y, si tenés PowerShell, `Get-Help`. Sirve para buscar cómo se escribe algo, no para que te den la función hecha. En el tramo 5, **sin ayuda**: lo que hiciste en los tramos anteriores y lo que viste en la clase.

**No hace falta Windows ni PowerShell.** La práctica completa se hace con papel o un editor de texto y los listados de ejemplo que trae: vos hacés el trabajo de PowerShell, paso a paso, y escribís qué saldría. Si tenés Windows, además podés comprobar en tu computadora lo que se indica como **opcional**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Si trabajás con el listado, tu evidencia es una predicción razonada, no una ejecución: decilo así en la entrega.

Tus funciones **solo consultan**. En esta práctica no se usa `Stop-Process` sobre ningún proceso que no hayas abierto vos.

## 1. Lo que dicen los textos (20 min)

1. **Antes de abrir nada**, escribí de memoria qué hace cada parte de `param ( [Parameter(Mandatory)] [string[]]$Name )` y qué se vería si alguien llama a la función sin `-Name`.
2. Abrí [PowerShell 101, capítulo 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), en inglés, y leé «Parameters». Anotá con tus palabras por qué conviene `ComputerName` y no `Computer`, y qué nombre de parámetro elegirías para una función que recibe el PID.
3. En la misma página, leé «Parameter validation» y «Error handling». Anotá qué pasa al pasar dos nombres a un parámetro `[string]` y por qué el primer `try/catch` de esa sección no atrapa el error.
4. En [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6), buscá si `-Name` acepta wildcards y si `-Id` los acepta.
5. Compará con el punto 1: marcá qué se sostuvo, qué cambió y con qué frase.

**Para retomar:** guardá tus notas, cada una con la sección de la que sale.

## El listado A

Listado **de ejemplo**, de un caso ficticio: los procesos de la computadora del mostrador que nos interesan, vistos desde una **sesión común**. Hay dos `copias` porque, desde la clase 6, se lanza una por cada disco. `WorkingSet64` está en bytes.

```text
PS> Get-Process | Sort-Object Id | Format-Table Id, ProcessName, WorkingSet64, Path

  Id ProcessName WorkingSet64 Path
  -- ----------- ------------ ----
1044 svchost         21995520
1320 svchost          9228288
2216 explorer       121180160 C:\Windows\explorer.exe
4172 caja            65761280 C:\Ferreteria\caja.exe
5120 respaldo         7516160
6248 copias           5971968 C:\Ferreteria\copias.exe
6904 copias           5877760 C:\Ferreteria\copias.exe
7312 powershell      72916992 C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
```

## 2. La función a mano (40 min)

1. Escribí `Get-FerProceso` **a mano**, en su primera versión: un parámetro `Name` obligatorio que acepta varios nombres, y tres propiedades en el resultado, `Id`, `ProcessName` y `MemoriaKB`. No la copies y pegues. Después compará con la lectura 1 y anotá cada diferencia y si cambia lo que hace.
2. Con el listado A, escribí la tabla exacta que saldría de cada línea, con las filas en su orden. Hacé la cuenta de `MemoriaKB`:

   ```powershell
   Get-FerProceso -Name copias
   Get-FerProceso -Name svchost, caja
   Get-FerProceso -Name copias | Where-Object MemoriaKB -gt 5800
   ```

3. Seguí la segunda línea **objeto por objeto**: qué recibe `Get-Process`, qué objetos salen de él, cuáles son las propiedades de lo que sale de `Select-Object` y qué propiedad del listado A ya no está.
4. Con esa respuesta, decidí qué mostraría `Get-FerProceso -Name svchost, caja | Where-Object WorkingSet64 -gt 10MB`. Justificalo antes de seguir.
5. Escribí una función nueva, `Get-FerProcesoPorId`, que reciba uno o varios PID y devuelva las mismas tres propiedades. Elegí el nombre del parámetro y su tipo, y escribí qué saldría con `4172, 6904`.

**Opcional, en Windows:** abrí PowerShell, pegá tu función y lanzá un proceso tuyo con `cmd /c start "" /min ping -n 600 127.0.0.1`. Antes de llamar a `Get-FerProceso -Name ping`, escribí qué esperás. Al terminar, cerrá la ventana del `ping`.

**Para retomar:** guardá las dos funciones y las tablas.

## 3. Lo que puede salir mal (40 min)

1. Pasá `Get-FerProceso` a la versión de la lectura 2, con `foreach`, `try/catch` y los dos warnings. Escribila vos y mirá la lectura solo para comprobar al final.
2. **La tabla, antes de comprobar.** Con el listado A, completá qué hace cada llamada en la **primera** versión y en la **segunda**: filas que salen, mensaje de error o warning, o si no llega a ejecutar el cuerpo.

   | Llamada | Primera versión | Segunda versión |
   | --- | --- | --- |
   | `-Name impresora` | | |
   | `-Name impre*` | | |
   | `-Name copias.exe` | | |
   | `-Name COPIAS` | | |
   | `-Name ''` | | |
   | sin `-Name` | | |
   | `-Name impresora, copias, caja` | | |

3. Para cada fila sin procesos, escribí qué puede concluir quien lee la segunda versión y qué no.
4. En la segunda versión, cambiá mentalmente `-ErrorAction Stop` por `-ErrorAction SilentlyContinue`. ¿Qué warning sale con `-Name impresora`? ¿Y con `-Name copias.exe`? ¿Qué se perdió?
5. Escribí `informe.ps1`, que cargue la función, consulte `copias` y `respaldo` y termine con un código distinto para «están los dos», «falta uno» y «faltan los dos». Anotá con el listado A qué código deja, y qué línea del listado habría que borrar para obtener cada uno de los otros. Ojo: hay dos filas de `copias`.

**Opcional, en Windows:** probá las filas de la tabla con nombres de tu computadora.

**Para retomar:** guardá la tabla, la segunda versión y `informe.ps1`.

## 4. Con qué permisos se mira (30 min)

1. Agregá a tu función la propiedad `Ruta`, con «no visible» cuando `Path` está vacío.
2. Con el listado A, escribí qué sale de `Get-FerProceso -Name copias, respaldo, svchost`.
3. **Antes de mirar el listado B**, escribí qué filas y qué columnas esperás que cambien si la misma consulta se hace en una sesión elevada, y cuáles no.
4. Compará con el **listado B**, de ejemplo: el mismo momento, en una sesión elevada. Solo se muestran las filas que cambian.

   ```text
     Id ProcessName WorkingSet64 Path
     -- ----------- ------------ ----
   1044 svchost         21995520 C:\Windows\System32\svchost.exe
   1320 svchost          9228288 C:\Windows\System32\svchost.exe
   5120 respaldo         7516160 C:\Ferreteria\respaldo.exe
   ```

5. El sobrino corre, en la sesión común, `Get-FerProceso -Name respaldo | Where-Object Ruta -like 'C:\Ferreteria\*'`, no ve nada y escribe: «respaldo no está corriendo». Escribí qué línea del listado A lo contradice, en qué paso se perdió el proceso y cómo redactarías el informe sin elevar la sesión.

**Para retomar:** guardá las dos salidas y tu versión del informe.

## 5. El informe de hoy (35 min)

Caso ficticio. A la mañana siguiente, el sobrino manda: «Copias: 2 procesos, como ayer. Memoria parecida. Todo normal». Marta te pide que lo revises antes de darlo por bueno. Este es el **listado C**, de ejemplo, de hoy, en una sesión común:

```text
PS> Get-Process | Sort-Object Id | Format-Table Id, ProcessName, WorkingSet64, Path

   Id ProcessName WorkingSet64 Path
   -- ----------- ------------ ----
 2216 explorer       122064896 C:\Windows\explorer.exe
 3380 copias           5976064 C:\Ferreteria\copias.exe
 4172 caja            66539520 C:\Ferreteria\caja.exe
 9016 copias           5328896 C:\Users\Public\copias.exe
10228 respaldo         7528448
```

Los programas de la ferretería se instalan en `C:\Ferreteria`. **Antes de usar tu función**, escribí si firmarías el informe del sobrino y qué dato te haría cambiar de idea. Después entregá:

- la salida de tu función para lo que decidas consultar, y el informe que le darías a Marta, con la sesión en la que se obtuvo;
- qué cambiarías en tus funciones para que mañana el informe avise solo, sin que alguien compare a ojo, y qué daría esa versión con los listados A y C;
- qué le recomendarías hacer a Marta con cada cosa, en qué orden y quién tendría que hacerlo;
- qué no podés saber con este listado.

**Para retomar:** guardá tu predicción, las salidas y el informe antes de abrir la solución.

> **Fuente:** las páginas de Microsoft Learn citadas son [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) y se enlazan para leerlas en el original. El comando `start` y sus opciones salen de [start](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/start), de Microsoft, también CC BY 4.0. Los listados, el caso y las consignas son propios.
