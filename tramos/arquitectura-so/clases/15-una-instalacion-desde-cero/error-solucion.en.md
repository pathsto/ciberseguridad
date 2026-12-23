---
original: 3102c586f792
---
# Solution: the second machine’s report

The wrong ones are **2**, **6** and **7**. Whatever is said about nginx or apt is a deduction: it wasn’t run on a virtual machine with Debian 13.

## The three wrong ones

**2. The last `$?` is the last command’s.** With `;`, each script runs whatever happened with the one before, and the `echo` shows only 3’s code. **Evidence:** case `e` in part 1, where 2 exited with 1 and a 0 was read at the end. **Minimal test:** `./2-sitio.sh /tmp/nada 8080; true; echo $?` shows a 0 after a failure. For example, 1 could have stopped for lack of a network on a machine that already had nginx, and 3 could have gone well all the same. **What you needed to notice it:** asking whose number it is. Maybe all three did finish well; this 0 doesn’t show it.

**6. The machine got fixed, not the sheet.** The permissions are right on `ferreteria-2` and nowhere else. **Evidence:** the report tells of a fix made by hand and of no run from scratch with the sheet. Class 14’s sheet asks for those permissions, but doesn’t say which commands set them, and on this machine that wasn’t enough. **Minimal test:** `rm -r /tmp/otra`, create the machine again and follow that sheet with the imitator, in a terminal with `umask 077`, running only the commands it contains. To create the folder and set the permissions you have to type commands the sheet doesn’t have: that already shows it isn’t enough. If you create the folder and the list and leave the permissions alone, the 403 is back. **What it doesn’t prove:** that someone who knows how couldn’t complete it anyway. **What you needed:** separating “this machine works” from “what’s written is enough.” For the second you have to write it down and start from scratch.

**7. 3 doesn’t know whose list it is.** It asks for `/lista.txt` and exits with 0 if someone delivers it. **Evidence:** case `g` in part 2: `listo`, code 0 and the contents of `agenda`. **Minimal test:** that same case, and then requesting the list and comparing it with Marta’s. **What you needed:** reading what the script checks. It uses `-o /dev/null`: the contents aren’t even looked at.

## The correct ones that look like them

- **1** is correct: 2 stops at the first missing folder. It resembles 2 in that it talks about a code, but it doesn’t ask more of it than it says.
- **3** is correct: Bash sets the 126 when it finds the file and can’t execute it, and the message names 2 itself, not something 2 called.
- **4** is correct. A 403 alone wouldn’t be enough to know it; the log line, with the list’s path, shows that this site answered and that the permissions stopped it.
- **5** is correct and is the one most easily confused with 7. Both are about checking what’s there, but 5 says how far its proof goes.
- **8** is correct: they’re data that belong to each machine. Neither `hostname` nor any machine name appears in the three scripts.
- **9** is correct: with a passing network problem, `update` leaves a warning and exits with 0. The one that fails afterwards is `install`.
