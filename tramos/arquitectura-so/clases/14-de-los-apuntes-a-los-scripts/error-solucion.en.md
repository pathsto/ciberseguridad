---
original: fdfff4df1129
---
# Solution: the scripts guide

The wrong ones are **2**, **5** and **9**. What’s said about nginx is a deduction: it wasn’t run on a virtual machine with Debian 13. The tests for 5 and 9 are only for the virtual machine from class 13, never for the rehearsal; when you finish, run 2 and 3 with your usual port.

## The three wrong ones

**2. Exiting with 0 and no errors doesn’t prove it’s idempotent.** Idempotent is about the state the machine is left in, and the exit code is about the commands. **Evidence:** `sitio-agrega.sh`, in reading 2, ran twice with code 0 and left the file with the block repeated. **Minimal test:** in `/tmp/ensayo`, a picture after each run and `diff` between the two; with `sitio-agrega.sh` it shows a difference in the contents, not just in the time. **What it took to notice:** asking what the test looks at. This one looks at whether there were complaints.

**5. `igual` is about the file, not about nginx.** `2-sitio.sh` compares what’s written and doesn’t touch the service. If an earlier run wrote 9090 and nobody reloaded, the script says `igual` three times and nginx is still on 8080. **Evidence:** the script doesn’t call `nginx`, `systemctl` or `curl`. **Minimal test:** on the virtual machine, run 2 with 9090 twice, without 3, and request `curl -i http://127.0.0.1:9090/lista.txt`: you expect it not to connect. **What it took:** separating written from loaded, as in class 13.

**9. The order matters even though each one can be repeated.** 3 loads what’s written **at that moment**. If it runs before 2, it loads the old port; then 2 writes the new one and nobody loads it. Besides, 3 would request the list on 9090 and exit with 1. **Evidence:** the table in reading 3, where 3 needs 2 with the same port. **Minimal test:** on the virtual machine, run `3-servicio.sh 9090` and then `2-sitio.sh / 9090`: you expect a 1 from the first, and 9090 not to answer at the end. **What it took:** seeing that repeating a step and moving it are different things.

## The correct ones that look like them

- **1** is correct: the three folders are checked before the first change. The output of case `h` in the practice shows it with another folder.
- **3** is correct and looks like 2, but it doesn’t lean on the absence of errors: it says what happens to the state. The folder is left as it was.
- **4** is correct: `nginx -t` stops before reloading, and the process that’s answering keeps what it had. When the machine is turned on, nginx would read the broken file.
- **6** is correct and is the one most easily confused with 5. Both talk about port 9090, but 6 states nothing about nginx: it talks about the file, which is what the script writes.
- **7** is correct: it says what the rehearsal shows and what it doesn’t.
- **8** is correct: `./2-sitio.sh "" 8080` receives two arguments. That’s why the script also checks that the first one starts with `/`.
