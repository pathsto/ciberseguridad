---
original: dfff188e1766
---
# Three ways to bring back nothing

## The same blank

Fictional case. One Tuesday, the nephew queries three things with the function from the previous reading. No printing program is running on that computer (*impresora* means printer).

```text
PS> Get-FerProceso -Name impresora
Get-Process: Cannot find a process with the name "impresora". Verify the process name and call the cmdlet again.
PS> Get-FerProceso -Name impre*
PS> Get-FerProceso -Name copias.exe
Get-Process: Cannot find a process with the name "copias.exe". Verify the process name and call the cmdlet again.
```

(The messages are shown trimmed: PowerShell also points to the line.)

All three queries come back without rows, for different reasons:

- **An exact name that isn’t there** gives an error.
- **A pattern with `*` that matches nothing** gives no error: you asked for “the ones that start like this,” and the answer is an empty list.
- **A misspelled name** gives the same error as an absent process. `copias` is running, but none is called `copias.exe`.

A report that shows all three as a blank space is no use to Marta.

## Errors that don’t stop anything

`Get-Process`’s error is a **non-terminating error**: it reports the problem and carries on with what’s left. With `-Name impresora, copias`, it writes the error for the printer and then shows the `copias` rows.

That has a consequence. PowerShell has a block for handling errors, `try { ... } catch { ... }`: it tries the first part and, if it fails, runs the second. But `catch` only handles **terminating errors**, the ones that cut execution short. With a non-terminating one, the red message appears anyway and the `catch` doesn’t run.

The common parameter `-ErrorAction` decides what to do with a non-terminating error:

| Value | What it does |
| --- | --- |
| `Continue` | Shows the message and carries on. It’s what happens if you say nothing |
| `Stop` | Turns it into a terminating one: now `catch` handles it |
| `SilentlyContinue` | Doesn’t show the message and carries on |

`SilentlyContinue` is tempting, because it leaves the screen clean. But it erases the only signal that told “it isn’t there” from “you misspelled the name.”

## A version that warns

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

(`$encontrados` holds the processes found; the warnings say “Couldn’t query” and “No matches for.”)

What’s new:

- **`foreach ($n in $Name)`** repeats the block once per name: a problem with one doesn’t take the others down with it. The rows also come out in the order you asked for the names.
- **`@( ... )`** stores the result as an array, even if it brings one process or none. That way `.Count` always says how many there are.
- **`Write-Warning`** writes a warning separate from the result. Whoever filters the output receives only processes, not warnings mixed in. Inside PowerShell, it’s the idea behind class 11’s `>&2`.
- **`$($_.Exception.Message)`** puts the error’s message in the warning. Inside a `catch`, `$_` is the error, not a process.
- **`continue`** moves on to the next name.

```text
PS> Get-FerProceso -Name impresora, impre*, copias
WARNING: No se pudo consultar 'impresora': Cannot find a process with the name "impresora". Verify the process name and call the cmdlet again.
WARNING: Sin coincidencias para 'impre*'.

  Id ProcessName MemoriaKB
  -- ----------- ---------
6248 copias           5832
6904 copias           5740
```

## When another program runs it

For the nightly report, the nephew writes `informe.ps1`, in the same folder:

```powershell
. "$PSScriptRoot\procesos.ps1"
$filas = @(Get-FerProceso -Name copias)
$filas
if ($filas.Count -eq 0) { exit 1 }
exit 0
```

`$PSScriptRoot` is the folder where the script is, and `$filas`, the rows. It’s launched with `powershell -File informe.ps1`, or with `pwsh -File informe.ps1` if you installed PowerShell 7. Whoever launches it receives an **exit code**, as in class 11: the one `exit` says. If the script doesn’t call `exit` and ends without a terminating error, the code is 0. A warning or a non-terminating error doesn’t change it.

To look at the rows, run `.\informe.ps1` in an open PowerShell and then type `$LASTEXITCODE`, which shows the code. With `-File`, the code arrives correctly, but the `exit` can cut off the table before it appears, even if you save the output to a file. This comes from the PowerShell 7.7.1 source code: we didn’t run it.

Careful: if you save the output with `>` from outside, for example from Bash, the warnings go into the file too, mixed in with the rows. This was observed with PowerShell 7.7.1 on macOS; it wasn’t tested with Windows PowerShell 5.1.

## To complete

The nephew deletes the line `if ($filas.Count -eq 0) { exit 1 }` and leaves the rest. That night `copias` isn’t running. Complete the reasoning, on paper:

1. `Get-Process` doesn’t find `copias` and, because of `-ErrorAction Stop`, its error is…
2. So the … block runs, which writes a warning, and `$filas` is left with … items.
3. The script ends with code …, and anyone who only looks at the code understands that…

The check asks about a similar case.

> **Source:** terminating and non-terminating errors, and `try`/`catch` with `-ErrorAction Stop`, were adapted from “Error handling” in [PowerShell 101, chapter 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), and from [about_Error_Handling](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling?view=powershell-7.6); the values of `-ErrorAction`, from [about_CommonParameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters?view=powershell-7.6); `$PSScriptRoot`, from [about_Automatic_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.6), and the exit code with `-File`, from [about_PowerShell_exe](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_powershell_exe?view=powershell-5.1) and [about_Pwsh](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pwsh?view=powershell-7.6). All by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and our own example. What `exit` does with `-File` and from an open session, from the [PowerShell 7.7.1 source code](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/System.Management.Automation/engine/ScriptCommandProcessor.cs), under the MIT license, which is only linked. That a pattern with no matches gives no error was observed in our own test with PowerShell 7.7.1’s `Get-Process` on macOS; so were the order of the rows and where warnings go with `-File` and `>`. The case, the scripts and the outputs are our own.
