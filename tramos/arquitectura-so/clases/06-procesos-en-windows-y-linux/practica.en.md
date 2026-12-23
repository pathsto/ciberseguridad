---
original: 2e048679053a
---
# Two systems, one table

**Help allowed: documentation** in parts 1 to 3: the book’s table of contents, the Microsoft documentation and the Linux man pages. In part 4, **no help**: what you gathered in the earlier parts and what you saw in the class. Everything is free and needs no account: the book’s table of contents and the documentation are open on the web, and you don’t need Windows, because part 3 includes a listing for anyone who doesn’t have it.

**Before checking**, write down what you expect: what a command shows, what number a column will have, what will happen to a process. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t. What you do in part 2 goes into the server log for this track: keep it.

Throughout the practice you’ll fill in this table. Copy it into your notebook or a file:

| Row | Linux: which column or file | Linux: your value | Windows: which column or property | Windows: value |
| --- | --- | --- | --- | --- |
| Process identifier | | | | |
| Thread identifiers | | | | |
| Which is the main thread | | | | |
| How many threads | | | | |
| Parent, while it lives | | | | |
| Parent, after it ends | | | | |
| What it has open | | | | |
| Physical memory | | | | |

## 1. The table of contents and the documentation (25 min)

1. **Before opening anything**, write in your own words what you think a process has on Windows and what each thread has, and what happens to a process when the one that created it ends.
2. Open the [Windows Internals, Part 1](https://www.microsoftpressstore.com/store/windows-internals-part-1-system-architecture-processes-9780735684188) page at Microsoft Press and find the “Table of Contents” tab or section. For each topic, write down the chapter and section where you’d look for it: how a process is created; what happens when it ends; what’s inside a thread; how to look at what a thread is doing; the stacks; the working set; address translation. You don’t need the book: only the table of contents.
3. Open [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads). Copy the list of what a process has and the list of what a thread has. Next to each item, write its equivalent on Linux according to classes 4 and 5, or “not covered yet.”
4. Open [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process) and [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread). Copy, with the section, what makes a process end, what happens to its children and what happens if the only active thread ends.
5. Compare with the [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html) man page: which Linux sentence says the same as the last one in your step 4?

**To pick up later:** keep together your answer from before, the sections from the table of contents and the quotes with their page.

## 2. Processes on your Linux (55 min)

Start the Debian virtual machine from class 3 and log in with your user. You’ll use `threads`, the two-thread program from class 5. If you don’t have it, write it and compile it again as in part 2 of that practice.

1. **Before running it**, fill in the “Linux: which column or file” column of the table and write what value you expect in each row, except the two about the parent.
2. Run `./threads 1000 600 &` and, while it waits, copy the output of:

   ```sh
   ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd -C threads
   grep -E '^(Tgid|Pid|PPid|Threads|VmRSS)' /proc/<PID>/status
   ls /proc/<PID>/fd | wc -l
   ```

   Fill in “Linux: your value” in the rows you can. For each one, mark **same as I expected**, **different** or **can’t tell from this output**.
3. **An orphan.** Before running it, write what `PPID` you expect the child to have after its parent ends. Then:

   ```sh
   bash -c 'sleep 600 & echo "child $!"; echo "parent $$"'
   ps -o pid,ppid,stat,cmd -p <child>
   ```

   The `bash` you launched creates a `sleep` in the background, shows the two numbers and ends. If the child’s `PPID` is neither the parent’s nor 1, find out who it is with `ps -o pid,cmd -p <PPID>` and look up what a *subreaper* is in the [PR_SET_CHILD_SUBREAPER(2const)](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html) man page. Fill in the row “Parent, after it ends.”
4. **An `exec`.** Before running it, write what PID you expect the `sleep` to have. Then:

   ```sh
   bash -c 'echo "PID $$"; exec sleep 601' &
   ps -o pid,ppid,cmd -C sleep
   ```

   Which row is this `sleep`? What number did the `bash` show and what number does the `sleep` have? Explain it with the “Effect on process attributes” section of [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html).
5. End what you left running: `kill <PID of threads> <child> <PID of sleep 601>`, and check with `ps` that nothing is left.

**To pick up later:** keep the outputs, the table with what you expected and what you observed, and your explanations.

## 3. A Windows listing (40 min)

There are two options. Pick one and say which in the submission.

**A. If you have Windows.** PowerShell comes installed and you don’t need to be an administrator. Before each command, write what you expect.

```powershell
cmd /c start "" /min ping -n 600 127.0.0.1
Get-CimInstance Win32_Process -Filter "Name='ping.exe'" |
  Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name
(Get-Process -Id <ProcessId>).Threads | Format-Table Id, ThreadState
Get-Process -Id <ProcessId> |
  Format-Table Id, ProcessName, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, HandleCount
Get-Process -Id <ParentProcessId>
```

The first command asks a `cmd.exe` to open `ping` in another window, minimized, and ends. When you’re done, close the `ping` with `Stop-Process -Id <ProcessId>`.

**B. If you don’t have Windows.** Use this listing. It’s from a fictional case, made for this class, with the same commands; on a real computer the numbers will be different.

```text
PS> cmd /c start "" /min ping -n 600 127.0.0.1
PS> Get-CimInstance Win32_Process -Filter "Name='ping.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name

ProcessId ParentProcessId ThreadCount HandleCount Name
--------- --------------- ----------- ----------- ----
     9412            8836           3          78 PING.EXE

PS> (Get-Process -Id 9412).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
9416        Wait
2196        Wait
7720        Wait

PS> Get-Process -Id 9412 |
>>   Format-Table Id, ProcessName, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, HandleCount

  Id ProcessName WS(K) HandleCount
  -- ----------- ----- -----------
9412 PING         4180          78

PS> Get-Process -Id 8836
Get-Process: Cannot find a process with the process identifier 8836.
```

With either option:

1. Fill in the Windows columns of the table. In the row “Which is the main thread,” say whether the output is enough to tell.
2. **Before looking** at the output of the last command, write what you expect it to say and why. Then explain what it shows about the `cmd.exe` and about `ParentProcessId`. What would you have to look at if `Get-Process` had shown a process with that number? Use the description of `ParentProcessId` in the [Win32_Process class](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process).
3. Compare row by row with what you saw on Linux. Mark each row as **the same under another name**, **similar but not directly comparable** or **different**, and justify it with the documentation.

**To pick up later:** keep the completed table and your justifications.

## 4. Marta’s report (40 min)

Fictional case. Marta looks after the hardware store’s computers. She moves the nightly backups from Windows to the Linux virtual machine and writes in her report:

“On Linux the program got heavier: `ps -L` shows three `copias` processes with 2216 KiB of RSS each, 6648 KiB in total, when on Windows it was a single process. Also, on Windows the antivirus warned every morning that `copias.exe` had process 5904 as its parent, which didn’t exist, and once 5904 was `notepad`: that shows someone was injecting code into it, and it’s one more reason to leave Windows. On Linux I’ll make `noche.sh` end with `exec ./copias`: that way `copias` keeps the script’s PID and no orphan is left.”

Decide what you’d sign from the report. **Before looking for evidence**, write your prediction for each of the three statements. Then gather what supports or contradicts it from what you did in parts 2 and 3 and from the documentation. Hand in your verdict on each statement, the version you’d sign and which part of the case you can’t check from your virtual machine.

**To pick up later:** keep your prediction, the evidence and the verdict before you open the solution.

> **Sources.** The table of contents of *Windows Internals, Part 1*, by Pavel Yosifovich, Mark E. Russinovich, Alex Ionescu and David A. Solomon, we only link to (it has no open license). The Microsoft pages cited are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and are linked to be read in the original. We only link to the man pages. The options of `Get-CimInstance`, `Format-Table` and `Get-Process` come from Microsoft’s PowerShell documentation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); `/min` and the quotes for the title in `start` come from the [start](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/start) page, by Microsoft, also CC BY 4.0. The listing for option B and Marta’s case are our own.
