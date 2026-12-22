---
original: 26d556a520d7
---
# The nephew’s quick guide

Fictional case. The nephew left Tomás this guide for querying processes on the counter computer. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it**, from the class or from the documentation, and **the minimal test** that would show it: one line of PowerShell, what whoever wrote the guide would expect to see and what would actually come out. You don’t need to run it. For the correct ones, write what supports them.

> **Quick guide to processes with PowerShell**
>
> 1. `Get-Process | Where-Object WorkingSet64 -gt 50MB` compares the property’s value, in bytes, even if the table on the screen shows memory in another unit.
> 2. `Get-Process -Name COPIAS` and `Get-Process -Name copias` bring back the same thing: the name isn’t case-sensitive.
> 3. `Get-Process -Name copias.exe` and `Get-Process -Name copias` bring back the same thing: PowerShell drops the extension, and that’s why the listing shows names without `.exe`.
> 4. To use a function saved in `procesos.ps1` in the console, you have to load it with `. .\procesos.ps1`; if the first dot is missing, the script runs and the function doesn’t stay.
> 5. It’s best to end the function with `Format-Table`: the output looks neat, and whoever calls it can keep filtering by the columns they see.
> 6. `try { Get-Process -Name impresora } catch { 'no está' }` doesn’t write “no está” (“it isn’t there”): without `-ErrorAction Stop`, that error doesn’t reach the `catch`.
> 7. `Get-Process -Name impre*` gives no error if no name matches: a function that wants to warn about it has to count how many processes it received.
> 8. With `-ErrorAction SilentlyContinue`, a misspelled name and a closed program leave the same result: nothing on the screen.
> 9. If `Path` shows up empty, the process didn’t come from a file on disk: it has to be treated as suspicious.

Tomás is going to use this guide for tomorrow’s report: whatever you don’t correct, he’ll believe.
