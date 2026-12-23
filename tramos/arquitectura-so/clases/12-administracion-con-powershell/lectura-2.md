# Tres maneras de no traer nada

## El mismo vacío

Caso ficticio. Un martes, el sobrino consulta tres cosas con la función de la lectura anterior. En esa computadora no hay ningún programa de impresión corriendo.

```text
PS> Get-FerProceso -Name impresora
Get-Process: Cannot find a process with the name "impresora". Verify the process name and call the cmdlet again.
PS> Get-FerProceso -Name impre*
PS> Get-FerProceso -Name copias.exe
Get-Process: Cannot find a process with the name "copias.exe". Verify the process name and call the cmdlet again.
```

(Los mensajes se muestran recortados: PowerShell también señala la línea.)

Las tres consultas vuelven sin filas, por razones distintas:

- **Un nombre exacto que no está** da un error.
- **Un patrón con `*` que no coincide con nada** no da ningún error: pediste «los que empiecen así» y la respuesta es una lista vacía.
- **Un nombre mal escrito** da el mismo error que un proceso ausente. `copias` está corriendo, pero ninguno se llama `copias.exe`.

Un informe que muestra las tres como un espacio en blanco no le sirve a Marta.

## Errores que no frenan

El error de `Get-Process` es un **non-terminating error**: informa el problema y sigue con lo que falta. Con `-Name impresora, copias`, escribe el error por la impresora y después muestra las filas de `copias`.

Eso tiene una consecuencia. PowerShell tiene un bloque para atender errores, `try { ... } catch { ... }`: prueba lo primero y, si falla, ejecuta lo segundo. Pero `catch` solo atiende **terminating errors**, los que cortan la ejecución. Con uno non-terminating, el mensaje rojo aparece igual y el `catch` no corre.

El parámetro común `-ErrorAction` decide qué hacer con un non-terminating error:

| Valor | Qué hace |
| --- | --- |
| `Continue` | Muestra el mensaje y sigue. Es lo que pasa si no decís nada |
| `Stop` | Lo convierte en terminating: ahora `catch` lo atiende |
| `SilentlyContinue` | No muestra el mensaje y sigue |

`SilentlyContinue` es tentador, porque deja la pantalla limpia. Pero borra la única señal que distinguía «no está» de «escribiste mal el nombre».

## Una versión que avisa

```powershell
function Get-FerProceso {
    [CmdletBinding()]
    param (
        [Parameter(Mandatory)]
        [string[]]$Name
    )
    foreach ($n in $Name) {
        try {
            $encontrados = @(Get-Process -Name $n -ErrorAction Stop)
        }
        catch {
            Write-Warning "No se pudo consultar '$n': $($_.Exception.Message)"
            continue
        }
        if ($encontrados.Count -eq 0) {
            Write-Warning "Sin coincidencias para '$n'."
            continue
        }
        $encontrados | Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } }
    }
}
```

Lo nuevo:

- **`foreach ($n in $Name)`** repite el bloque una vez por nombre: un problema con uno no se lleva a los demás. Además, las filas salen en el orden en que pediste los nombres.
- **`@( ... )`** guarda el resultado como array, aunque traiga un proceso o ninguno. Así `.Count` siempre dice cuántos hay.
- **`Write-Warning`** escribe un warning, un aviso aparte del resultado. Quien filtre la salida recibe solo procesos, no warnings mezclados. Dentro de PowerShell, es la idea del `>&2` de la clase 11.
- **`$($_.Exception.Message)`** pone en el warning el mensaje del error. Dentro de un `catch`, `$_` es el error, no un proceso.
- **`continue`** pasa al nombre siguiente.

```text
PS> Get-FerProceso -Name impresora, impre*, copias
WARNING: No se pudo consultar 'impresora': Cannot find a process with the name "impresora". Verify the process name and call the cmdlet again.
WARNING: Sin coincidencias para 'impre*'.

  Id ProcessName MemoriaKB
  -- ----------- ---------
6248 copias           5832
6904 copias           5740
```

## Cuando lo corre otro programa

Para el informe nocturno, el sobrino escribe `informe.ps1`, en la misma carpeta:

```powershell
. "$PSScriptRoot\procesos.ps1"
$filas = @(Get-FerProceso -Name copias)
$filas
if ($filas.Count -eq 0) { exit 1 }
exit 0
```

`$PSScriptRoot` es la carpeta donde está el script. Se lanza con `powershell -File informe.ps1`, o con `pwsh -File informe.ps1` si instalaste PowerShell 7. El que lo lanza recibe un **código de salida**, como en la clase 11: el que diga `exit`. Si el script no llama a `exit` y termina sin un terminating error, el código es 0. Un warning o un non-terminating error no lo cambian.

Para mirar las filas, corré `.\informe.ps1` en una PowerShell abierta y después escribí `$LASTEXITCODE`, que muestra el código. Con `-File`, el código llega bien, pero el `exit` puede cortar la tabla antes de que aparezca, también si guardás la salida en un archivo. Esto sale del código fuente de PowerShell 7.7.1: no lo ejecutamos.

Ojo: si guardás la salida con `>` desde afuera, por ejemplo desde Bash, los warnings también van al archivo, mezclados con las filas. Se observó con PowerShell 7.7.1 en macOS; con Windows PowerShell 5.1 no se probó.

## Para completar

El sobrino borra la línea `if ($filas.Count -eq 0) { exit 1 }` y deja el resto. Esa noche `copias` no está corriendo. Completá la razón, en papel:

1. `Get-Process` no encuentra `copias` y, por `-ErrorAction Stop`, su error es…
2. Entonces corre el bloque…, que escribe un warning, y `$filas` queda con … elementos.
3. El script termina con el código…, y quien solo mira el código entiende que…

El chequeo pregunta por un caso parecido.

> **Fuente:** los terminating y non-terminating errors, y `try`/`catch` con `-ErrorAction Stop`, se adaptaron de «Error handling» en [PowerShell 101, capítulo 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), y de [about_Error_Handling](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling?view=powershell-7.6); los valores de `-ErrorAction`, de [about_CommonParameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters?view=powershell-7.6); `$PSScriptRoot`, de [about_Automatic_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.6), y el código de salida con `-File`, de [about_PowerShell_exe](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_powershell_exe?view=powershell-5.1) y [about_Pwsh](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pwsh?view=powershell-7.6). Todos de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. Qué hace `exit` con `-File` y desde una sesión abierta, del [código de PowerShell 7.7.1](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/System.Management.Automation/engine/ScriptCommandProcessor.cs), de licencia MIT, que solo se enlaza. Que un patrón sin coincidencias no da error se observó en una prueba propia con el `Get-Process` de PowerShell 7.7.1 en macOS; el orden de las filas y el destino de los warnings con `-File` y `>`, también. El caso, los scripts y las salidas son propios.
