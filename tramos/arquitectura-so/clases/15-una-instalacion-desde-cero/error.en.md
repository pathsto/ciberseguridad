---
original: 03a4d3a258af
---
# The second machine’s report

Fictional case. The nephew set up a second server for the hardware store with class 14’s scripts and sheet, and left Marta this report. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you’d run, what you expect it to give and, if you were able to try it, what it gave. For the correct ones, write what supports them.

You can test in `/tmp/otra`, without `sudo` and with the imitator. Anything that needs `/` or a real nginx is tested only on a virtual machine of your own; if you don’t have one, write the test and don’t run it.

> **Report on the installation on `ferreteria-2`**
>
> 1. The first time, 2 said the `precios` folder was missing and exited with 1. More things could have been missing: it stops at the first one it doesn’t find.
> 2. Later I ran all three on a single line, separated with `;`, and the `echo $?` at the end gave 0. All three finished well.
> 3. When I ran the freshly copied 2 without `sudo`, I saw `bash: ./2-sitio.sh: Permission denied` and a 126. It says nothing about the site: the script never got started, so nothing was checked or changed.
> 4. 3 failed with a 403, and `error.log`, nginx’s error log, shows the list’s path with `Permission denied`. The site was loaded; permissions were missing along the path.
> 5. The site’s file has the same hash on both machines. That confirms that 2 wrote the same thing on both, and it says nothing about the prices.
> 6. I set the permissions by hand, without touching the sheet, ran 3 again and it gave `listo`. The sheet and the scripts are enough to set up a third machine.
> 7. 3 confirms that 8080 delivers `lista.txt`. If another site were answering instead of ours, it would have exited with 1.
> 8. `/etc/hostname` and `/etc/machine-id` come out different when the two machines are compared. That’s to be expected, and none of the three scripts depends on them.
> 9. Without a network, 1 may not stop until `apt-get install`, even though the problem was already there in the `apt-get update` on the line before.

Marta is going to keep this report for the next installation: whatever you don’t correct, she’ll believe.
