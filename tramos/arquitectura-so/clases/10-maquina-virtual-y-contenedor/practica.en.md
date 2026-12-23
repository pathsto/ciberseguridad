---
original: 10626f580c95
---
# The same task in three places

**Help allowed: documentation** in parts 1 to 4: the Docker and Microsoft texts, Docker’s documentation and the man pages (`man 7 namespaces`, `man 1 nproc` or man7.org). In part 5, **no help** for the predictions and the ruling: what you gathered in the earlier parts and what you saw in the class. Everything is free and needs no account: the texts are open on the web, Docker is installed from Debian’s packages and the Alpine and Debian images are downloaded from Docker Hub without signing up.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. What you do in parts 2 to 4 goes into the track’s server log: keep it.

## 1. What the texts say (20 min)

1. **Before opening anything**, write in your own words which part of an operating system a container brings and which part it uses from the machine where it runs.
2. Open [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), by Docker, and read “What a container is” and “Containers versus virtual machines.” Write down the three things a container gets, according to the text, and what separates containers from each other and what separates virtual machines.
3. Open [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), by Microsoft. Write in your own words what the rows “Isolation,” “Operating system” and “Guest compatibility” of the table say. What does Microsoft’s text add about the version of the system a container can run?
4. Compare with your answer to point 1: mark what held up, what changed and with which sentence of which text.

**To pick up again:** keep your earlier answer together with the notes, each with the section it comes from.

## 2. Docker in your virtual machine (35 min)

Start the Debian virtual machine from class 3. You need `sudo`; if your account can’t use it, log in as root with `su -` and drop the `sudo` at the front of everything that follows; where it says `sudo -u tomas`, use `runuser -u tomas --` instead. **Don’t add your account to the `docker` group**, even if some guide recommends it: in part 4 you’ll see why.

1. Check with `df -h /` and `free -m` how much free disk and memory the virtual machine has. Docker and the two images take a few hundred MB; if you have less than 1 GB of free disk, free up space before going on.
2. Install Docker from Debian’s packages and download the two images:

   ```sh
   sudo apt update
   sudo apt install docker.io
   sudo docker pull alpine:3.22
   sudo docker pull debian:trixie
   ```

   Check with `sudo docker images` that both are there.
3. **The prediction.** Make a table with four rows: your computer, the virtual machine, an Alpine container and a Debian container, both running in the virtual machine. For each row, write what you expect `uname -r` and the first line of `/etc/os-release` to show. That file only exists on Linux: if your computer has Windows or macOS, think about what you’ll find in that cell.
4. **The test.** In the virtual machine, run `uname -r` and `head -2 /etc/os-release`. Then:

   ```sh
   sudo docker run --rm alpine:3.22 sh -c 'uname -r; head -2 /etc/os-release'
   sudo docker run --rm debian:trixie sh -c 'uname -r; head -2 /etc/os-release'
   ```

   For your computer: if it’s Linux or macOS, `uname -r` in a terminal; if it’s Windows, `ver` in the Command Prompt, which shows the Windows version. `head -2 /etc/os-release` only works if your computer is Linux: on macOS that file doesn’t exist (`sw_vers` shows the version), and on Windows neither the file nor the `head` command exists; in those cases, write “doesn’t exist” in the cell. Compare each cell with your prediction.
5. **The drawing.** Draw on paper your computer’s stack, like the diagram in reading 1: the hardware, your computer’s system, VirtualBox, the virtual machine and the two containers. In each layer, write which kernel handles the programs of that layer and where its system files come from, with the output that backs it up next to it. Tell what an output shows from what you know from how each place is built: an equal `uname -r` in two layers doesn’t prove by itself that it’s the same kernel, and an equal `/etc/os-release` doesn’t say who handles the programs. Mark in the drawing what changes and what stays the same when the same task, `uname -r; head -2 /etc/os-release`, is run in each place.

**To pick up again:** keep the table with predictions and results, the outputs and the drawing.

## 3. What it sees and what it can use (35 min)

1. Leave a container running:

   ```sh
   sudo docker run -d --rm --name prueba alpine:3.22 sleep 600
   ```

   **Before looking**, write down: which PID you expect `sleep` to have inside and outside, which account you expect it to show in the virtual machine and which hostname `hostname` will show inside.
2. Check it with `sudo docker top prueba -o pid,ppid,user,args`, with `ps -o pid,ppid,user,args -p <PID>` (the PID `docker top` gave), with `sudo docker exec prueba ps` and with `hostname` inside (`sudo docker exec prueba hostname`) and outside.
3. Compare the namespaces: `readlink /proc/self/ns/pid /proc/self/ns/uts` in the virtual machine, `sudo docker exec prueba readlink /proc/1/ns/pid` and `sudo readlink /proc/<PID>/ns/pid` from the virtual machine. Which two match and what does that tell you?
4. **A signal to PID 1.** Write down what you expect to happen to the container if you send it the terminate signal from the virtual machine: `sudo kill <PID>`. Try it and look at `sudo docker ps`. Then time how long it takes to stop: `time sudo docker stop prueba`. Look up in [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), in “The namespace init process,” and in [docker container stop](https://docs.docker.com/reference/cli/docker/container/stop/), what explains what you saw.
5. **The caps.** Before each command, write down what you expect from each line:

   ```sh
   sudo docker run --rm --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
   sudo docker run --rm --cpus 0.5 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
   sudo docker run --rm --cpuset-cpus 0 alpine:3.22 nproc
   ```

   `--cpuset-cpus 0` lets the container use only CPU number 0. Explain why `nproc` changes with that option and not with `--cpus`. If your virtual machine has a single CPU, `nproc` will give 1 in all three cases and the comparison shows nothing: power it off and assign it 2 CPUs, as in class 3, or, if you can’t, write what you would expect with more than one and mark it as not checked.
6. **Going over the cap.** This command tries to gather 200 MB in memory with a 64 MB cap. Write down what you expect, run it and look at the exit code:

   ```sh
   sudo docker run --rm --memory 64m alpine:3.22 sh -c 'head -c 200m /dev/zero | tail > /dev/null'; echo "salida: $?"
   ```

   Look up in the section “Memory Interface Files” of [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), under `memory.max`, what the kernel does when a group reaches its cap.

At the end, `sudo docker ps -a` must not show any container: with `--rm`, each one was removed when it finished.

**To pick up again:** keep each prediction with its output next to it.

## 4. Root and the hardware store’s folder (35 min)

You’ll use the `/srv/ferreteria` tree and the accounts from class 9. If they’re gone, create them again with points 1 and 2 of part 2 of class 9’s practice. Your account numbers may differ from the reading’s: check yours with `id marta`, `id tomas` and `sudo ls -ln /srv/ferreteria`. It needs `sudo` because the tree is 751 and `pedidos` 770: your own account can’t list them.

1. **The table, before testing.** Make a table with three rows, one for each way of running the container, and four columns: read `sueldos.txt`, add a line to `stock.txt`, list `pedidos` and create a file in `pedidos`. In each cell write “yes” or the error you expect. The three ways:
   - as root: `sudo docker run --rm -v /srv/ferreteria:/datos alpine:3.22 <command>`;
   - with Tomás’s account: `sudo docker run --rm --user "$(id -u tomas):$(id -g tomas)" -v /srv/ferreteria:/datos alpine:3.22 <command>`;
   - as root, read-only: `sudo docker run --rm -v /srv/ferreteria:/datos:ro alpine:3.22 <command>`.
2. Check each cell. The commands, inside the container, are `cat /datos/sueldos.txt`, `sh -c 'echo prueba-root-1 0 >> /datos/stock.txt'`, `ls /datos/pedidos` and `touch /datos/pedidos/prueba-root-1.txt`. Use a new name in each test, for the line and for the file: `prueba-root-1` in the first row, `prueba-tomas-1` in the second and `prueba-ro-1` in the third; if you repeat the practice, move on to the next number. Before each `touch`, check with `sudo ls -l /srv/ferreteria/pedidos` that the name doesn’t exist: on a file that already exists, `touch` creates nothing, it only changes its date, and it doesn’t measure whether you can create in the folder. After each write that works, look in the virtual machine with `sudo ls -l` at who ended up as owner and what changed.
3. **Tomás, inside and outside.** Compare `sudo -u tomas ls /srv/ferreteria/pedidos` (as root without `sudo`, `runuser -u tomas -- ls /srv/ferreteria/pedidos`) with the second way in the table. If they differ, look at which groups the process has in each case (`sudo -u tomas id`, or `runuser -u tomas -- id`, and the same `--user` with the `id` command). Try adding the group with `--group-add "$(getent group ferreteria | cut -d: -f3)"`, with a new name for the line and the file (`prueba-grupo-1`), and explain what changed.
4. **Two similar errors.** Write down the message Tomás got when he couldn’t read `sueldos.txt` and the one root got when it couldn’t create its file with `:ro`. Which one is fixed with `chmod` and which isn’t? Look up in [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), section “Errors,” which condition each one describes (`EACCES` and `EROFS`).
5. **The `docker` group.** Check who is in the group with `getent group docker`. Read the warning in “Manage Docker as a non-root user” in [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/) and explain with your table from point 1 why that group gives root-level privileges. **Don’t add anyone to the group.**
6. Don’t remove anything: the test files stay as evidence for the log, with the owner each one got. The lines you added to `stock.txt` start with `prueba-`: write them down in the log and, if you want to take them out, do it with an editor (`sudo nano /srv/ferreteria/stock.txt`), making sure they’re only those.

**To pick up again:** keep the table with your predictions, the outputs and the owners of what was created.

## 5. The nephew’s report (35 min)

Fictional case. The nephew tried the label program in the hardware store’s virtual machine and left Marta this report:

“1. The container uses the whole of Debian, kernel included: I ran `uname -r` in the `debian:trixie` container and it gave a kernel from the 6.12 series, which is Debian 13’s.
2. I ran it with `--cpus 0.5` so it wouldn’t take CPU away from everything else, but it didn’t work: inside, `nproc` gave the same as in the virtual machine.
3. `docker stop` took ten seconds because the container has to shut down its system, like a virtual machine when it powers off.
4. The salaries are safe even if I mount all of `/srv/ferreteria`: `sueldos.txt` is 600 and belongs to Marta, and the container isn’t Marta.”

Decide what you would sign in the report. **Before looking for evidence**, write your prediction for each statement: whether it’s correct, and if not, what refutes it. Then gather what supports or contradicts it with what you did in parts 2 to 4 and, if needed, with a new minimal test in your virtual machine. Watch out: a statement can have the fact right and the conclusion wrong.

Hand in your ruling on each statement, the `docker run` you would sign for the label program (which only has to read `precios/lista.txt`), with the reason for each option, and which part of the case you can’t check from your virtual machine.

**To pick up again:** keep your prediction, the evidence and the ruling before opening the solution.

> **Source:** [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), by Docker, and the rest of Docker’s documentation are only linked (Apache 2.0). [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), by Microsoft, has a [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license; here it’s only linked. The `docker.io` package is [Debian 13’s](https://packages.debian.org/trixie/docker.io). The man pages and the kernel documentation are only linked. The case and the nephew’s report are our own.
