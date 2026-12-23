# Solución de referencia: una función para consultar procesos

**Qué se probó.** Las funciones y sus salidas se ejecutaron con PowerShell 7.7.1 en macOS, con un reemplazo de `Get-Process` que devuelve los datos ficticios de los listados. Los mensajes de error se compararon con los del `Get-Process` real de esa versión, y se muestran recortados. También se comprobó con él el orden de las filas. **No se probó nada en Windows ni con Windows PowerShell 5.1**: ahí puede cambiar la forma de los mensajes y, según la configuración, el idioma. Los listados A, B y C son inventados para la clase.

Compará tramo por tramo. Lo que importa es que cada conclusión salga de una evidencia y que digas qué no demuestra.

## 1. Lo que dicen los textos

- `param` declara los parámetros; `Mandatory`, que hay que darlo; `[string[]]`, que acepta un array de strings; `$Name` es su nombre. Sin `-Name`, PowerShell lo pide antes de ejecutar el cuerpo.
- «Parameters» recomienda los nombres que ya usan los cmdlets, para que quien conoce PowerShell los adivine. Para un PID, `Id`, como en `Get-Process -Id`.
- Dos nombres a un `[string]` dan un error de conversión: el cuerpo no se ejecuta. El primer `try/catch` no atrapa nada porque es un non-terminating error; falta `-ErrorAction Stop`.
- `-Name` acepta wildcards; `-Id`, no.

Lo que esto no demuestra: que tu versión de PowerShell haga exactamente eso.

## 2. La función a mano

La función es la de la lectura 1. Diferencias que no cambian el resultado: los saltos de línea, usar `Label` en lugar de `Name` en la calculated property o poner `[CmdletBinding()]` en un renglón aparte. Diferencias que sí: `[string]` sin corchetes, `Format-Table` al final o dividir por `1000`.

```text
PS> Get-FerProceso -Name copias

  Id ProcessName MemoriaKB
  -- ----------- ---------
6248 copias           5832
6904 copias           5740

PS> Get-FerProceso -Name svchost, caja

  Id ProcessName MemoriaKB
  -- ----------- ---------
4172 caja            64220
1044 svchost         21480
1320 svchost          9012

PS> Get-FerProceso -Name copias | Where-Object MemoriaKB -gt 5800

  Id ProcessName MemoriaKB
  -- ----------- ---------
6248 copias           5832
```

La cuenta: $5971968 / 1024 = 5832$.

**Objeto por objeto.** `Get-Process` recibe dos nombres y produce tres objetos de proceso, con todas sus propiedades y ordenados por nombre: `caja` sale primero aunque se pidió segunda. `Select-Object` recibe esos tres y produce tres objetos **nuevos**, con `Id`, `ProcessName` y `MemoriaKB`. `WorkingSet64` y `Path` ya no están.

**El filtro por `WorkingSet64`** no muestra nada, ni error. Dos procesos superan los 10 MB, `svchost` 1044 y `caja`, pero lo que llega a `Where-Object` no tiene esa propiedad: su valor es `$null`, y `$null` no es mayor que 10 MB. Hay que filtrar por `MemoriaKB -gt 10240` o filtrar antes del `Select-Object`.

**Por PID:**

```powershell
function Get-FerProcesoPorId {
    [CmdletBinding()]
    param (
        [Parameter(Mandatory)]
        [int[]]$Id
    )
    Get-Process -Id $Id |
        Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } }
}
```

Con `4172, 6904` salen `caja`, 64220, y `copias`, 5740. El tipo `[int[]]` rechaza `-Id copias` antes de consultar nada. El `Id` del parámetro y el del resultado son cosas distintas con el mismo nombre.

Lo que no demuestra: que `caja` sea el programa de la caja. Solo dice su nombre.

## 3. Lo que puede salir mal

| Llamada | Primera versión | Segunda versión |
| --- | --- | --- |
| `-Name impresora` | Error de `Get-Process`, sin filas | Warning «No se pudo consultar», sin filas |
| `-Name impre*` | Nada: ni filas ni mensaje | Warning «Sin coincidencias» |
| `-Name copias.exe` | El mismo error que `impresora` | El mismo warning que `impresora` |
| `-Name COPIAS` | Las dos filas de `copias` | Las dos filas de `copias` |
| `-Name ''` | Error: el argumento es un string vacío. El cuerpo no se ejecuta | Igual |
| sin `-Name` | PowerShell pide el valor. El cuerpo no se ejecuta | Igual |
| `-Name impresora, copias, caja` | Error por `impresora` y tres filas: `caja` y las dos `copias` | Warning por `impresora` y tres filas: las dos `copias` y `caja` |

**Qué se puede concluir.** Con `impresora`: en ese momento no había un proceso con ese nombre exacto. No se sabe si el programa está instalado, si corrió antes o si se llama de otra manera. Con `impre*`: ningún nombre empezaba así, con el mismo límite. Con `copias.exe`: lo mismo que con `impresora`, y acá la causa es el nombre mal escrito, porque `copias` está en el listado. El warning no distingue esas dos; por eso conviene mostrar el nombre pedido.

**Con `SilentlyContinue`**, el error no llega al `catch`: `$encontrados` queda vacío y sale «Sin coincidencias» para `impresora` y también para `copias.exe`. La función sigue avisando, pero se perdió el mensaje original, que en otra falla diría algo distinto de «no está».

**`informe.ps1`:**

```powershell
. "$PSScriptRoot\procesos.ps1"
$faltan = 0
foreach ($n in 'copias', 'respaldo') {
    $filas = @(Get-FerProceso -Name $n)
    $filas
    if ($filas.Count -eq 0) { $faltan = $faltan + 1 }
}
exit $faltan
```

Con el listado A sale con **0**. Sin la fila de `respaldo`, con **1**. Sin una sola de las filas de `copias`, sigue saliendo con **0**, porque queda la otra: para que `copias` falte hay que borrar las dos. Sin las tres filas, **2**. Si a Marta le importa que haya **dos** copias, una por disco, este código no se lo dice: habría que comparar `.Count` con 2.

Si lo corrés con `-File` y no ves las filas, no es una falla de tu script: el `exit` puede cortar la tabla. Corrélo en una PowerShell abierta y mirá `$LASTEXITCODE`, como en la lectura 2.

Lo que no demuestra: que las copias terminen bien. Un proceso que está corriendo puede estar trabado.

## 4. Con qué permisos se mira

```text
PS> Get-FerProceso -Name copias, respaldo, svchost

  Id ProcessName MemoriaKB Ruta
  -- ----------- --------- ----
6248 copias           5832 C:\Ferreteria\copias.exe
6904 copias           5740 C:\Ferreteria\copias.exe
5120 respaldo         7340 no visible
1044 svchost         21480 no visible
1320 svchost          9012 no visible
```

En la sesión elevada cambia solo la columna `Ruta` de las tres últimas filas. Las filas son las mismas: en este ejemplo, la sesión común ya veía que los procesos existían.

**El informe del sobrino.** La fila `5120 respaldo` del listado A lo contradice. El proceso se perdió en el `Where-Object`: `no visible` no se parece a `C:\Ferreteria\*`, y el filtro trató «no sé» como «no cumple». Una redacción posible: «`respaldo` está corriendo (PID 5120). No pude ver desde qué archivo, porque la sesión no era elevada. Falta comprobar que sea el de `C:\Ferreteria`».

Lo que no demuestra: que en una computadora real cambien justo esas columnas. El listado B es de ejemplo.

## 5. El informe de hoy

**La predicción.** «Dos procesos, como ayer» es cierto y no alcanza: la cantidad y la memoria son lo que menos dice sobre qué programa es. El dato que decide es la ruta.

```text
PS> Get-FerProceso -Name copias, respaldo, caja

   Id ProcessName MemoriaKB Ruta
   -- ----------- --------- ----
 3380 copias           5836 C:\Ferreteria\copias.exe
 9016 copias           5204 C:\Users\Public\copias.exe
10228 respaldo         7352 no visible
 4172 caja            64980 C:\Ferreteria\caja.exe
```

Las filas siguen el orden en que se pidieron los nombres, porque la función los consulta de a uno. Si pediste otros nombres o en otro orden, tu tabla también vale.

**El informe para Marta.** «Obtenido hoy en una sesión común. No firmo "todo normal". Hay dos procesos `copias`, pero uno, el 9016, arrancó desde `C:\Users\Public`, no desde `C:\Ferreteria`. El otro, el 3380, arrancó desde la carpeta esperada. `respaldo` está corriendo y no pude ver desde dónde. `caja` está donde corresponde.»

**La función que avisa sola:**

```powershell
function Compare-FerProceso {
    [CmdletBinding()]
    param (
        [Parameter(Mandatory)]
        [string]$Name,
        [Parameter(Mandatory)]
        [string]$RutaEsperada
    )
    $filas = @(Get-FerProceso -Name $Name)
    if ($filas.Count -eq 0) {
        [pscustomobject]@{ Id = $null; ProcessName = $Name; Ruta = $null; Resultado = 'sin proceso' }
    }
    foreach ($f in $filas) {
        if ($f.Ruta -eq 'no visible') { $r = 'no se sabe' }
        elseif ($f.Ruta -eq $RutaEsperada) { $r = 'coincide' }
        else { $r = 'distinta' }
        [pscustomobject]@{ Id = $f.Id; ProcessName = $f.ProcessName; Ruta = $f.Ruta; Resultado = $r }
    }
}
```

`[pscustomobject]@{ ... }` arma un objeto con esas propiedades. No hace falta que la tuya sea igual. Sí que tenga **por lo menos tres resultados** para un proceso que está: coincide, no coincide y no se sabe. Con dos, `respaldo` caería en uno equivocado. Consultando `copias`, `respaldo` y `caja`, cada uno con su ruta en `C:\Ferreteria`:

```text
Listado A                                          Listado C

  Id ProcessName Resultado                            Id ProcessName Resultado
  -- ----------- ---------                            -- ----------- ---------
6248 copias      coincide                           3380 copias      coincide
6904 copias      coincide                           9016 copias      distinta
5120 respaldo    no se sabe                        10228 respaldo    no se sabe
4172 caja        coincide                           4172 caja        coincide
```

(Se omite la columna `Ruta` para que entren las dos.)

**Las recomendaciones, en orden.**

1. **No cerrar ni borrar nada todavía.** Preguntar a quienes usan la computadora si alguien copió `copias.exe` a `C:\Users\Public`, y anotar la hora, el PID y la ruta. Cerrar el proceso puede borrar información y, si resulta legítimo, cortar una copia.
2. **Que Marta, o quien administre la computadora, repita la consulta en una sesión elevada**, para ver la ruta de `respaldo`.
3. **Averiguar por qué hay una sola copia desde `C:\Ferreteria`.** Ayer eran dos, una por disco. Puede haber un disco sin copiar, y eso importa aunque el 9016 resulte inofensivo.
4. Si nadie reconoce el 9016, tratarlo como un incidente: decide Marta, con alguien que sepa hacerlo.

**Lo que no se puede saber.** Qué hace el 9016: una ruta inesperada no prueba que sea malicioso, y una esperada no prueba que el archivo sea el original. Tampoco quién lo lanzó, desde cuándo corre ni qué pasó durante la noche. El listado es de un solo momento.

> **Fuente:** lo que dicen «Parameters», «Parameter validation» y «Error handling» se resumió de [PowerShell 101, capítulo 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), y los wildcards, de [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6), los dos de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Las funciones, las salidas, los listados y el caso son propios.
