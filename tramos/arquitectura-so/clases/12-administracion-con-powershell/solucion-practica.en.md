---
original: 56637ddb16c6
---
# Reference solution: a function to query processes

**What was tested.** The functions and their outputs were run with PowerShell 7.7.1 on macOS, with a replacement for `Get-Process` that returns the listings’ fictional data. The error messages were compared with those of that version’s real `Get-Process`, and are shown trimmed. The order of the rows was also checked with it. **Nothing was tested on Windows or with Windows PowerShell 5.1**: there, the form of the messages can change and, depending on the configuration, so can the language. Listings A, B and C are made up for the class.

Compare part by part. What matters is that each conclusion comes from evidence and that you say what it doesn’t prove.

## 1. What the texts say

- `param` declares the parameters; `Mandatory`, that it has to be given; `[string[]]`, that it accepts an array of strings; `$Name` is its name. Without `-Name`, PowerShell asks for it before running the body.
- “Parameters” recommends the names cmdlets already use, so that anyone who knows PowerShell can guess them. For a PID, `Id`, as in `Get-Process -Id`.
- Two names to a `[string]` give a conversion error: the body doesn’t run. The first `try/catch` catches nothing because it’s a non-terminating error; `-ErrorAction Stop` is missing.
- `-Name` accepts wildcards; `-Id` doesn’t.

What this doesn’t prove: that your version of PowerShell does exactly that.

## 2. The function by hand

The function is the one from reading 1. Differences that don’t change the result: line breaks, using `Label` instead of `Name` in the calculated property or putting `[CmdletBinding()]` on a separate line. Differences that do: `[string]` without brackets, `Format-Table` at the end or dividing by `1000`.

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

The calculation: $5971968 / 1024 = 5832$.

**Object by object.** `Get-Process` receives two names and produces three process objects, with all their properties and sorted by name: `caja` comes out first even though it was asked for second. `Select-Object` receives those three and produces three **new** objects, with `Id`, `ProcessName` and `MemoriaKB`. `WorkingSet64` and `Path` are no longer there.

**The filter by `WorkingSet64`** shows nothing, not even an error. Two processes exceed 10 MB, `svchost` 1044 and `caja`, but what reaches `Where-Object` doesn’t have that property: its value is `$null`, and `$null` isn’t greater than 10 MB. You have to filter by `MemoriaKB -gt 10240` or filter before the `Select-Object`.

**By PID:**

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

With `4172, 6904` you get `caja`, 64220, and `copias`, 5740. The `[int[]]` type rejects `-Id copias` before querying anything. The parameter’s `Id` and the result’s are different things with the same name.

What it doesn’t prove: that `caja` is the cash register program. It only says its name.

## 3. What can go wrong

| Call | First version | Second version |
| --- | --- | --- |
| `-Name impresora` | `Get-Process` error, no rows | “No se pudo consultar” warning, no rows |
| `-Name impre*` | Nothing: no rows and no message | “Sin coincidencias” warning |
| `-Name copias.exe` | The same error as `impresora` | The same warning as `impresora` |
| `-Name COPIAS` | The two `copias` rows | The two `copias` rows |
| `-Name ''` | Error: the argument is an empty string. The body doesn’t run | Same |
| without `-Name` | PowerShell asks for the value. The body doesn’t run | Same |
| `-Name impresora, copias, caja` | Error for `impresora` and three rows: `caja`, then the two `copias` | Warning for `impresora` and three rows: the two `copias`, then `caja` |

**What can be concluded.** With `impresora`: at that moment there was no process with that exact name. You don’t know whether the program is installed, whether it ran earlier or whether it has another name. With `impre*`: no name started that way, with the same limit. With `copias.exe`: the same as with `impresora`, and here the cause is the misspelled name, because `copias` is in the listing. The warning doesn’t tell those two apart; that’s why it helps to show the name that was asked for.

**With `SilentlyContinue`**, the error doesn’t reach the `catch`: `$encontrados` is left empty and “Sin coincidencias” comes out for `impresora` and also for `copias.exe`. The function still warns, but the original message was lost, and in another failure it would say something other than “it isn’t there.”

**`informe.ps1`** (`$faltan` counts how many are missing):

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

With listing A it exits with **0**. Without the `respaldo` row, with **1**. Without just one of the `copias` rows, it still exits with **0**, because the other one is left: for `copias` to be missing you have to delete both. Without all three rows, **2**. If Marta cares that there are **two** copies, one per disk, this code doesn’t tell her: you’d have to compare `.Count` with 2.

If you run it with `-File` and don’t see the rows, that isn’t a fault in your script: the `exit` can cut off the table. Run it in an open PowerShell and look at `$LASTEXITCODE`, as in reading 2.

What it doesn’t prove: that the backups finish properly. A process that’s running can be stuck.

## 4. With which permissions you look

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

In the elevated session, only the `Ruta` column of the last three rows changes. The rows are the same: in this example, the regular session already saw that the processes existed.

**The nephew’s report.** The row `5120 respaldo` in listing A contradicts it. The process was lost at the `Where-Object`: `no visible` doesn’t look like `C:\Ferreteria\*`, and the filter treated “I don’t know” as “doesn’t meet the condition.” A possible wording: “`respaldo` is running (PID 5120). I couldn’t see which file it runs from, because the session wasn’t elevated. It still has to be checked that it’s the one in `C:\Ferreteria`.”

What it doesn’t prove: that on a real computer exactly those columns change. Listing B is a sample.

## 5. Today’s report

**The prediction.** “Two processes, same as yesterday” is true and isn’t enough: the count and the memory are what says least about which program it is. What decides is the path.

```text
PS> Get-FerProceso -Name copias, respaldo, caja

   Id ProcessName MemoriaKB Ruta
   -- ----------- --------- ----
 3380 copias           5836 C:\Ferreteria\copias.exe
 9016 copias           5204 C:\Users\Public\copias.exe
10228 respaldo         7352 no visible
 4172 caja            64980 C:\Ferreteria\caja.exe
```

The rows follow the order the names were asked for, because the function queries them one at a time. If you asked for other names or in another order, your table is valid too.

**The report for Marta.** “Obtained today in a regular session. I don’t sign off on ‘all normal.’ There are two `copias` processes, but one, 9016, started from `C:\Users\Public`, not from `C:\Ferreteria`. The other, 3380, started from the expected folder. `respaldo` is running and I couldn’t see from where. `caja` is where it should be.”

**The function that warns on its own** (`RutaEsperada` is the expected path; the results say “no process,” “unknown,” “matches” and “different”):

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

`[pscustomobject]@{ ... }` builds an object with those properties. Yours doesn’t have to be the same. It does have to have **at least three results** for a process that’s there: matches, doesn’t match and unknown. With two, `respaldo` would fall into a wrong one. Querying `copias`, `respaldo` and `caja`, each with its path in `C:\Ferreteria`:

```text
Listing A                                          Listing C

  Id ProcessName Resultado                            Id ProcessName Resultado
  -- ----------- ---------                            -- ----------- ---------
6248 copias      coincide                           3380 copias      coincide
6904 copias      coincide                           9016 copias      distinta
5120 respaldo    no se sabe                        10228 respaldo    no se sabe
4172 caja        coincide                           4172 caja        coincide
```

(The `Ruta` column is left out so both fit.)

**The recommendations, in order.**

1. **Don’t close or delete anything yet.** Ask the people who use the computer whether someone copied `copias.exe` to `C:\Users\Public`, and write down the time, the PID and the path. Closing the process can erase information and, if it turns out to be legitimate, cut off a backup.
2. **Have Marta, or whoever administers the computer, repeat the query in an elevated session**, to see `respaldo`’s path.
3. **Find out why there’s only one copy from `C:\Ferreteria`.** Yesterday there were two, one per disk. There may be a disk that isn’t being backed up, and that matters even if 9016 turns out to be harmless.
4. If nobody recognizes 9016, treat it as an incident: Marta decides, with someone who knows how to handle it.

**What can’t be known.** What 9016 does: an unexpected path doesn’t prove it’s malicious, and an expected one doesn’t prove the file is the original. Nor who launched it, since when it’s been running or what happened during the night. The listing is of a single moment.

> **Source:** what “Parameters,” “Parameter validation” and “Error handling” say was summarized from [PowerShell 101, chapter 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), and wildcards, from [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6), both by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation and summary. The functions, the outputs, the listings and the case are our own.
