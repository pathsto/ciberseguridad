---
original: 94f885d33e3c
---
# The scripts guide

Fictional case. The nephew left Marta this guide for using the class’s three scripts on the hardware store’s server, which is already running. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you’d run, what you expect it to give and, if you were able to try it, what it gave. For the correct ones, write what supports them.

You can test in `/tmp/ensayo`, without `sudo`. Anything that needs `/` or a real nginx is tested only on the virtual machine from class 13; if you don’t have it, write the test and don’t run it.

> **Guide to using the scripts**
>
> 1. If the `sites-available` folder is missing, `2-sitio.sh` exits with 1 and writes nothing: it checks what it needs before making the first change.
> 2. To know whether a script is idempotent, it’s enough to run it twice in a row: if the second time it exits with 0 and shows no errors, it is.
> 3. `mkdir -p` can be left in a script that’s run many times: if the folder is already there, it gives no error and doesn’t touch what’s inside.
> 4. If `3-servicio.sh` stops at `nginx -t`, the site that was already running can still be seen, but it’s better not to reboot the machine until it’s fixed.
> 5. If `2-sitio.sh / 9090` says `igual` on all three lines, nginx is already answering on 9090: there was nothing left to change.
> 6. Going from 8080 to 9090 with `2-sitio.sh` doesn’t leave both ports in the file: it writes the whole file, it doesn’t add lines to it.
> 7. Rehearsing `2-sitio.sh` in `/tmp/ensayo` shows which file and which links it leaves, but not that nginx understands that file.
> 8. An empty argument counts as an argument: checking that `$#` is 2 isn’t enough to know that the root arrived properly.
> 9. Since all three scripts can be repeated, to change the port it makes no difference whether you run 3 before or after 2: what matters is that both have run by the end.

Marta is going to give this guide to whoever she hires: whatever you don’t correct, they’ll believe.
