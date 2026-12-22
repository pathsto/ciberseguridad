---
original: 17d892e621c9
---
# What your session can’t see

## One more column

Fictional case. Marta asks something the function doesn’t answer: “Is that `copias` ours?” The name alone isn’t enough: anyone can call another program `copias.exe`. The nephew adds the path of the file each process started from, which is in the `Path` property:

```text
PS> Get-Process -Name copias, respaldo | Select-Object -Property Id, ProcessName, Path

  Id ProcessName Path
  -- ----------- ----
6248 copias      C:\Ferreteria\copias.exe
6904 copias      C:\Ferreteria\copias.exe
5120 respaldo
```

`respaldo` (another backup program) has no path, and no error appeared. Is it running from nowhere?

## A blank that isn’t a value

`Path` comes from the process’s **main module**, the file it started with. The `Get-Process` documentation warns that, to query the modules (the main executable and the libraries it loaded) of processes that aren’t yours, you have to open PowerShell with **“Run as administrator,”** which is called an **elevated** session. In this case, the system launches `respaldo` with another account, and the nephew’s session is a regular one.

When PowerShell can’t get a property, `Select-Object` neither stops nor warns: it leaves the cell empty. It happens outside Windows too. In our own test on macOS, with a regular account, on process 1, which belongs to root:

```text
PS> Get-Process -Id 1 | Select-Object -Property Id, ProcessName, WorkingSet64, StartTime

Id ProcessName WorkingSet64 StartTime
-- ----------- ------------ ---------
 1 launchd                0
```

The start date was left empty and the memory, at **0**. Seconds later, the system’s `ps` showed 16,352 KiB for that process. The 0 wasn’t a measurement: it was a value that session couldn’t see. This was observed on macOS and doesn’t say which columns go missing on Windows; it shows that an empty cell, and sometimes a 0, can mean “I don’t know.”

Elevating the session doesn’t guarantee everything either. The Windows documentation says some of the system’s own processes can’t be opened. And there’s another possible cause of an empty `Path`: a 32-bit PowerShell querying a 64-bit process.

## Let the report say so

The function from reading 2, with one more property in `Select-Object`:

```powershell
        $encontrados | Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } },
            @{ Name = 'Ruta'; Expression = { if ($_.Path) { $_.Path } else { 'no visible' } } }
```

`Ruta` is the path, and `no visible` means “not visible.” `if ($_.Path)` is true if the property holds something. The same query in the two sessions:

```text
PS> Get-FerProceso -Name respaldo   # regular session

  Id ProcessName MemoriaKB Ruta
  -- ----------- --------- ----
5120 respaldo         7340 no visible

PS> Get-FerProceso -Name respaldo   # elevated session

  Id ProcessName MemoriaKB Ruta
  -- ----------- --------- ----
5120 respaldo         7340 C:\Ferreteria\respaldo.exe
```

The process is the same; what changed is what the session can see. It’s the point from class 11: a report has to say which account it was obtained with and, on Windows, whether the session was elevated.

Elevating has a cost: everything that runs in that session has those permissions. Before running a `.ps1` elevated, look at who can modify it, as you did when installing the scripts in `/usr/local/bin`.

One limit remains that no session solves: `Get-Process` shows the processes **at that moment**. It doesn’t say what was running at three in the morning.

## To decide without help

Fictional case. The nephew proposes three daily reports so Marta knows whether today’s backups are the usual ones, the ones in `C:\Ferreteria`:

1. `Get-FerProceso -Name copias*`, in a regular session, and send Marta how many rows came out.
2. `Get-FerProceso -Name copias, respaldo`, in an elevated session, with the time and the account, and compare each `Ruta` with the expected one.
3. `Get-FerProceso -Name copias, respaldo | Where-Object Ruta -like 'C:\Ferreteria\*'`, in a regular session, and send her only what comes out.

Before the check, decide which one you’d sign off on and what each of the other two would hide from Marta.

## To take with you

- In PowerShell, objects with properties go through the pipeline. A function returns objects, and formatting goes at the end.
- An absent exact name gives an error; a pattern with no matches doesn’t. For `catch` to handle `Get-Process`’s error, you need `-ErrorAction Stop`.
- An empty cell can be a value your session can’t see. The report has to say so, and say in which session it was obtained.
- A process’s name doesn’t say which program it is. The path gets closer, but it doesn’t prove what it does either.

> **Source:** that an elevated session is needed for the modules of other accounts’ processes, that `Path` is left empty in a 32-bit PowerShell facing a 64-bit process and what the main module is, adapted from [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6); that errors inside a calculated property are ignored in most cmdlets, from [about_Calculated_Properties](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_calculated_properties?view=powershell-7.6), and that some system processes can’t be opened, from [OpenProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocess). All by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, summary and our own example. The process 1 output is from our own test with PowerShell 7.7.1 on macOS; the others are examples, with fictional processes.
