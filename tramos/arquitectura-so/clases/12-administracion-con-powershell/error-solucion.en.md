---
original: 29710db5bdd4
---
# Solution: the nephew’s quick guide

The wrong ones are **3**, **5** and **9**.

## The three wrong ones

**3. `copias.exe` doesn’t bring back the same as `copias`.** It’s true that the listing shows names without `.exe`, because the `ProcessName` property doesn’t include the extension. But `-Name` compares against that property and strips nothing from what you type: no process is called `copias.exe`. **Minimal test:** `Get-Process -Name powershell.exe` from a Windows PowerShell console. Whoever wrote the guide would expect a row; what comes out is `Cannot find a process with the name "powershell.exe"`. In our own test, with PowerShell 7.7.1 on macOS, `-Name pwsh.exe` gave that error while `pwsh` was running. **What it took to notice:** the fact is true; the conclusion assumes a correction nobody makes. It’s serious because the error is identical to that of a closed program.

**5. After `Format-Table` you can no longer filter.** The table looks the same, but what comes out of the function is formatting instructions, not processes. **Minimal test:** `Get-Process | Format-Table Id, WorkingSet64 | Where-Object WorkingSet64 -gt 0`. You’d expect almost all the processes; none comes out, and no error either. **What it took:** separating what you see from what goes through the pipeline. Formatting goes at the end, and whoever calls the function adds it.

**9. An empty `Path` doesn’t say the file is missing.** It can be another account’s process seen from a session that isn’t elevated, a system process that can’t be opened or a 32-bit PowerShell facing a 64-bit process. **Minimal test:** `Get-Process | Where-Object { -not $_.Path }` in a regular session and in an elevated one. If the statement were true, the list would be the same; what’s expected, according to the documentation, is for it to shrink, because the files were there and the session didn’t see them. It’s the case of `respaldo` in listings A and B. **What it took:** asking what else would produce the same empty cell.

## The correct ones that look like them

- **2** looks like the partner of 3, and it’s correct: the comparison isn’t case-sensitive. That one difference doesn’t matter doesn’t mean none does.
- **1** is correct: the filter looks at the object’s property. It doesn’t have the flaw of 5 because there was no `Format-Table` before it; the table is put together at the end.
- **6, 7 and 8** talk about the same thing, bringing back nothing, and all three are correct. In 6, the error exists but it’s non-terminating: the red message appears and `catch` doesn’t run. In 7, there’s no error. In 8, there’s an error and it was hidden.
- **8** resembles 9 because both start from a blank. The difference is that 8 says two causes can’t be told apart, and 9 picks one without evidence.
- **4** is correct: without the dot, the script creates the function in its own scope, which disappears when it ends.

Shortcuts that don’t work here: of the pair 2 and 3, only one is wrong, but in the group 6, 7 and 8 there’s none, and 5 and 9 have no partner. Length doesn’t work either: 9 is among the shortest and 3, among the longest.

> **Source:** `ProcessName` without an extension, from [Process.ProcessName](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.process.processname); that format commands can’t be piped to most others, from [PowerShell 101, chapter 5](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/05-formatting-aliases-providers-comparison?view=powershell-7.6); the causes of an empty `Path`, from [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6) and [OpenProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocess). All by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation and summary. The guide and the tests are our own.
