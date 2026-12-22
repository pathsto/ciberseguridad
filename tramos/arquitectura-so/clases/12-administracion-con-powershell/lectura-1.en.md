---
original: 4244ff78040a
---
# From one line to a function

## The question every morning

Fictional case. On the hardware store’s counter computer, which runs Windows, `copias.exe` backs up the business’s files, as in class 6. Every morning Marta wants to know whether it’s running and how much memory it uses. Her nephew opens **PowerShell**, the administration shell that comes with Windows, and types:

```powershell
Get-Process -Name copias
```

`Get-Process` is a **cmdlet**, one of PowerShell’s own commands. Cmdlets are named with a verb and a noun: `Get` only queries, `Stop` stops. `-Name` is a **parameter**, and `copias`, its value. The name goes without `.exe`: the property that holds the process’s name includes neither the extension nor the path.

## Objects, not text

In Bash, `|` passes **text** to the next command. In PowerShell it passes **objects**: each process is an object with **properties** that have a name and a value, such as `Id`, `ProcessName` or `WorkingSet64`, the working set from class 6, in bytes. The table you see on the screen is only put together at the end, to display it. A series of commands joined with `|` is called a **pipeline**.

That’s why there’s no need to cut out columns. This line picks the processes that use more than 50 MB:

```powershell
Get-Process | Where-Object WorkingSet64 -gt 50MB
```

`Where-Object` looks at the property of each object and lets through the ones that meet the condition. `-gt` is “greater than,” and `50MB` is a number: 52,428,800. It doesn’t matter whether the screen shows that column, or in what unit.

## A worked case: `Get-FerProceso`

The nephew doesn’t want to retype the line every morning. He saves it in a **function**, inside a file called `procesos.ps1`:

```powershell
function Get-FerProceso {
    [CmdletBinding()]
    param (
        [Parameter(Mandatory)]
        [string[]]$Name
    )
    Get-Process -Name $Name |
        Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } }
}
```

Part by part:

1. **`function Get-FerProceso { ... }`** gives the block a name. An approved verb, `Get`, because it only queries; and the prefix `Fer` (from *ferretería*, hardware store), so it doesn’t clash with a command that already exists.
2. **`param ( ... )`** declares the parameters. It’s called `$Name`, the same as in `Get-Process`: anyone who knows the cmdlet already knows how to use the function.
3. **`[string[]]`** is the type: an array of strings. It allows asking for `-Name copias, caja`. With `[string]`, without the inner brackets, two names would give an error.
4. **`[Parameter(Mandatory)]`** makes it required. If it’s missing, PowerShell asks for it before running the body. It’s class 11’s `$#` check, but declared instead of programmed.
5. **`[CmdletBinding()]`** turns it into an **advanced function**: it receives the parameters common to all cmdlets, such as `-ErrorAction`, from the next reading.
6. **`Select-Object`** returns new objects, with only the properties you ask for. The one inside `@{ }` is a **calculated property**: `Name` is what it’s called (`MemoriaKB`, memory in KB) and `Expression`, how it’s obtained. `$_` is the object passing through, and `/ 1KB` divides by 1024.

The function has no `return`: in PowerShell, whatever each line produces and nobody stores comes out as a result.

## Using it

```text
PS> . .\procesos.ps1
PS> Get-FerProceso -Name copias, caja

  Id ProcessName MemoriaKB
  -- ----------- ---------
4172 caja            64220
6248 copias           5832
6904 copias           5740

PS> Get-FerProceso -Name copias, caja | Where-Object MemoriaKB -gt 5800

  Id ProcessName MemoriaKB
  -- ----------- ---------
4172 caja            64220
6248 copias           5832
```

`caja` comes out first even though you asked for it second: `Get-Process` sorts what it finds by name and, if the name repeats, by `Id`.

**Where this class’s outputs come from.** They’re examples: the hardware store’s processes don’t exist. The functions were run with PowerShell 7.7.1 on macOS, with a replacement for `Get-Process` that returns that fictional data. The order of the rows was checked with that version’s real `Get-Process`. They weren’t tested on Windows or with Windows PowerShell 5.1, the version that comes installed: if you use Windows, check it and write down any difference.

The first line has **two dots**: one alone, a space and the path. A script runs in its own **scope**, the space where its variables and functions exist, and what it creates there disappears when it ends. The leading dot, which is called **dot sourcing**, runs it in your session’s scope, and the function stays available. The `.\` says the file is in the current folder.

On Windows, moreover, the **execution policy** can prevent a `.ps1` from running. `Get-ExecutionPolicy` says which one applies. It’s a help against carelessness, not a security barrier: the documentation makes clear that it can be bypassed by pasting the content into the console. You can do just that with your function for the practice, without changing the execution policy.

## The table goes at the end

The nephew tries a variant that ends in `| Format-Table`, “so it looks neat.” On its own, it shows the same thing. But when he filters it:

```text
PS> Get-FerProceso -Name copias, caja | Where-Object MemoriaKB -gt 5800
PS>
```

Nothing, and no error. `Format-Table` replaces the objects with instructions for drawing a table, which no longer have the `MemoriaKB` property. The rule: **a function returns objects; the format is chosen by whoever calls it**, at the end of the pipeline.

> **Source:** the structure of the function, approved verbs, the prefix, `param`, the `[string[]]` type, `Mandatory` and `CmdletBinding` were adapted from [PowerShell 101, chapter 9, “Functions”](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), and that formatting goes at the end, from [chapter 5](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/05-formatting-aliases-providers-comparison?view=powershell-7.6), of Mike F. Robbins’s book on Microsoft Learn. `Get-Process` and its properties in bytes, from [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6); that the name includes neither `.exe` nor the path, from [Process.ProcessName](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.process.processname); calculated properties, from [about_Calculated_Properties](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_calculated_properties?view=powershell-7.6); the result without `return`, from [about_Return](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_return?view=powershell-7.6); the scope and dot sourcing, from [about_Scripts](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scripts?view=powershell-7.6), and the execution policy, from [about_Execution_Policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.6). All by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and our own example. The sorting by name and by `Id` was observed in our own test with PowerShell 7.7.1 on macOS and confirmed in the [`Get-Process` source code](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/Microsoft.PowerShell.Commands.Management/commands/management/Process.cs), under the MIT license, which is only linked. The case, the function and the outputs are our own.
