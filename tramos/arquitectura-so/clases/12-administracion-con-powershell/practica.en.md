---
original: 0bccc9aec88c
---
# A function to query processes

**Help allowed: documentation** in parts 1 to 4: the class texts, the linked Microsoft Learn pages and, if you have PowerShell, `Get-Help`. It’s for looking up how to write something, not for getting the function done for you. In part 5, **no help**: what you did in the earlier parts and what you saw in the class.

**You don’t need Windows or PowerShell.** The whole practice is done with paper or a text editor and the sample listings it includes: you do PowerShell’s work, step by step, and write what would come out. If you have Windows, you can also check on your computer what’s marked as **optional**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. If you work with the listing, your evidence is a reasoned prediction, not a run: say so in what you hand in.

Your functions **only query**. This practice doesn’t use `Stop-Process` on any process you didn’t open yourself.

## 1. What the texts say (20 min)

1. **Before opening anything**, write from memory what each part of `param ( [Parameter(Mandatory)] [string[]]$Name )` does and what you’d see if someone calls the function without `-Name`.
2. Open [PowerShell 101, chapter 9](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6) and read “Parameters.” Write down in your own words why `ComputerName` is better than `Computer`, and which parameter name you’d choose for a function that receives the PID.
3. On the same page, read “Parameter validation” and “Error handling.” Write down what happens when you pass two names to a `[string]` parameter and why the first `try/catch` in that section doesn’t catch the error.
4. In [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6), look up whether `-Name` accepts wildcards and whether `-Id` does.
5. Compare with step 1: mark what held up, what changed and with which sentence.

**To pick up again:** keep your notes, each with the section it comes from.

## Listing A

A **sample** listing, from a fictional case: the processes on the counter computer that interest us, seen from a **regular session**. There are two `copias` because, since class 6, one is launched for each disk. `WorkingSet64` is in bytes.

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

(`caja` is the cash register program.)

## 2. The function by hand (40 min)

1. Write `Get-FerProceso` **by hand**, in its first version: a required `Name` parameter that accepts several names, and three properties in the result, `Id`, `ProcessName` and `MemoriaKB`. Don’t copy and paste it. Then compare with reading 1 and write down each difference and whether it changes what the function does.
2. With listing A, write the exact table that would come out of each line, with the rows in their order. Do the `MemoriaKB` calculation:

   ```powershell
   Get-FerProceso -Name copias
   Get-FerProceso -Name svchost, caja
   Get-FerProceso -Name copias | Where-Object MemoriaKB -gt 5800
   ```

3. Follow the second line **object by object**: what `Get-Process` receives, which objects come out of it, what the properties are of what comes out of `Select-Object` and which property from listing A is no longer there.
4. With that answer, decide what `Get-FerProceso -Name svchost, caja | Where-Object WorkingSet64 -gt 10MB` would show. Justify it before going on.
5. Write a new function, `Get-FerProcesoPorId` (“by ID”), that receives one or more PIDs and returns the same three properties. Choose the parameter’s name and its type, and write what would come out with `4172, 6904`.

**Optional, on Windows:** open PowerShell, paste your function and launch a process of your own with `cmd /c start "" /min ping -n 600 127.0.0.1`. Before calling `Get-FerProceso -Name ping`, write what you expect. When you finish, close the `ping` window.

**To pick up again:** keep the two functions and the tables.

## 3. What can go wrong (40 min)

1. Turn `Get-FerProceso` into the version from reading 2, with `foreach`, `try/catch` and the two warnings. Write it yourself and look at the reading only to check at the end.
2. **The table, before checking.** With listing A, fill in what each call does in the **first** version and in the **second**: rows that come out, error message or warning, or whether it never gets to run the body.

   | Call | First version | Second version |
   | --- | --- | --- |
   | `-Name impresora` | | |
   | `-Name impre*` | | |
   | `-Name copias.exe` | | |
   | `-Name COPIAS` | | |
   | `-Name ''` | | |
   | without `-Name` | | |
   | `-Name impresora, copias, caja` | | |

3. For each row with no processes, write what someone reading the second version can conclude and what they can’t.
4. In the second version, mentally change `-ErrorAction Stop` to `-ErrorAction SilentlyContinue`. Which warning comes out with `-Name impresora`? And with `-Name copias.exe`? What was lost?
5. Write `informe.ps1`, which loads the function, queries `copias` and `respaldo` and ends with a different code for “both are there,” “one is missing” and “both are missing.” Write down which code it leaves with listing A, and which line of the listing you’d have to delete to get each of the others. Careful: there are two `copias` rows.

**Optional, on Windows:** try the table’s rows with names from your computer.

**To pick up again:** keep the table, the second version and `informe.ps1`.

## 4. With which permissions you look (30 min)

1. Add the `Ruta` property to your function, with “no visible” when `Path` is empty.
2. With listing A, write what comes out of `Get-FerProceso -Name copias, respaldo, svchost`.
3. **Before looking at listing B**, write which rows and which columns you expect to change if the same query is made in an elevated session, and which won’t.
4. Compare with **listing B**, a sample: the same moment, in an elevated session. Only the rows that change are shown.

   ```text
     Id ProcessName WorkingSet64 Path
     -- ----------- ------------ ----
   1044 svchost         21995520 C:\Windows\System32\svchost.exe
   1320 svchost          9228288 C:\Windows\System32\svchost.exe
   5120 respaldo         7516160 C:\Ferreteria\respaldo.exe
   ```

5. The nephew runs, in the regular session, `Get-FerProceso -Name respaldo | Where-Object Ruta -like 'C:\Ferreteria\*'`, sees nothing and writes: “respaldo isn’t running.” Write which line of listing A contradicts him, at which step the process was lost and how you’d word the report without elevating the session.

**To pick up again:** keep the two outputs and your version of the report.

## 5. Today’s report (35 min)

Fictional case. The next morning, the nephew sends: “Copias: 2 processes, same as yesterday. Similar memory. All normal.” Marta asks you to review it before accepting it. This is **listing C**, a sample, from today, in a regular session:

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

The hardware store’s programs are installed in `C:\Ferreteria`. **Before using your function**, write whether you’d sign off on the nephew’s report and what piece of information would make you change your mind. Then hand in:

- your function’s output for whatever you decide to query, and the report you’d give Marta, with the session it was obtained in;
- what you’d change in your functions so that tomorrow the report warns on its own, without anyone comparing by eye, and what that version would give with listings A and C;
- what you’d recommend Marta do about each thing, in what order and who should do it;
- what you can’t know with this listing.

**To pick up again:** keep your prediction, the outputs and the report before opening the solution.

> **Source:** the Microsoft Learn pages cited are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and are linked to be read in the original. The `start` command and its options come from [start](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/start), by Microsoft, also CC BY 4.0. The listings, the case and the instructions are our own.
