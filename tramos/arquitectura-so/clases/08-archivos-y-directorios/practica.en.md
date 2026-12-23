---
original: 36876c4d73bf
---
# Your file tree, name by name

**Help allowed: documentation** in parts 1 to 3: the book and the man pages (`man ln`, `man 2 unlink`, `man 7 path_resolution` or man7.org). In part 4, **no help**: what you gathered in the earlier parts and what you saw in the class. Everything is free and needs no account: the book is open on the web and everything else runs in your virtual machine.

**Before checking**, write down what you expect: which inode number, how many links, which error or which change in `df`. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. What you do in parts 2 and 3 adds to the stage’s server log: save it.

## 1. The book (25 min)

1. **Before opening anything**, write in your own words where you think Linux stores a file’s name, what `rm` does and what difference there is between `ln` and `ln -s`.
2. Open chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), “Interlude: Files and Directories.” In §39.1, note with the page how a path is represented: what a file’s low-level name is, which pairs a directory stores, where the tree starts and what an absolute path is. In figure 39.1, write the absolute path of the two files that have the same name.
3. In §39.10 and §39.14, note why the call `rm` uses is called `unlink` and when a file is really freed. In §39.11, which two entries an empty directory has. In §39.15, why the symbolic link `file2` in the example takes 4 bytes and what a dangling reference is.
4. Open [chapter 40](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf), §40.6, and read only the subsection “Reading A File From Disk.” Note why the root’s inode number has to be known in advance and what it usually is.
5. Compare with your answer to point 1: mark what held up, what changed and with which sentence from the book.

**To pick up again:** keep together your earlier answer and the notes with their section and page.

## 2. Names and inodes on your machine (45 min)

Start the Debian virtual machine from class 3 and log in with **your user, not root**.

1. Check which file system the root has with `df -T /` and write it down: the class’s formula for a directory’s links applies to ext4.
2. Build the class’s tree in your home folder:

   ```sh
   mkdir -p ~/ferreteria/precios ~/ferreteria/pedidos
   cd ~/ferreteria
   printf 'tornillos 40\ntuercas 25\n' > stock.txt
   printf 'martillo 9800\npinza 4500\ndestornillador 3200\n' > precios/lista.txt
   ```

3. **Before running it**, write down what relationship you expect between the numbers in these three outputs: which number from `ls -ai pedidos` has to show up again in `ls -ai`, and which one in `ls -ai precios`. Then:

   ```sh
   ls -ai
   ls -ai pedidos
   ls -ai precios
   ```

   On paper, draw arrows between each number that appears twice and say which entry of which directory names it.
4. **Before running it**, write down which inode number you expect for `/` and how many links for `.`, `precios`, `pedidos` and `stock.txt`. Then:

   ```sh
   stat -c '%i %h %F %n' / . precios pedidos stock.txt
   ```

5. **A path by hand.** Choose a convoluted relative path that ends in `stock.txt`, with at least one `..`, for example `precios/../pedidos/../stock.txt`. Write, step by step, which inode the kernel stands on after each component, with your machine’s numbers. Check that it opens with `strace -e trace=openat cat <your path>`.
6. **Two errors.** Before each command, write down which error you expect `openat` to return and at which component the path stops:

   ```sh
   strace -e trace=openat cat facturas/enero.txt
   strace -e trace=openat cat stock.txt/enero
   strace -e trace=openat cat precios
   ```

   The third one doesn’t fail in `openat`: find in the trace which call fails and with which error, and explain it with what you read about directories in §39.11. If you want to see how a directory is really read, run `strace -e trace=openat,getdents64 ls -a precios` and look up in [getdents(2)](https://man7.org/linux/man-pages/man2/getdents.2.html) what that call does.

**To pick up again:** save your predictions, the outputs and the drawing with the arrows.

## 3. Links and removal (45 min)

1. **The opening question, on your machine.** Before each step, write down what you expect it to show:

   ```sh
   ln stock.txt respaldo.txt
   stat -c '%i %h %s %n' stock.txt respaldo.txt
   echo 'clavos 70' >> stock.txt
   cat respaldo.txt
   strace -e trace=unlinkat rm stock.txt
   stat -c '%i %h %s %n' respaldo.txt
   ```

   Then, to leave the tree as it was, run `mv respaldo.txt stock.txt`. Did the inode number change? Look with `strace -e trace=renameat2 mv stock.txt stock2.txt` at which call `mv` uses, and put it back with `mv stock2.txt stock.txt`.
2. **A dangling link.** Before each step, write down what you expect:

   ```sh
   ln -s ../stock.txt pedidos/atajo
   stat -c '%i %h %F %s %N' pedidos/atajo
   cat pedidos/atajo
   mv stock.txt stock-dic.txt
   cat pedidos/atajo
   mv stock-dic.txt stock.txt
   ```

   Explain the link’s size and the error from the second `cat`. Also try `ln pedidos pedidos2` and write down which error it gives and why.
3. **A directory’s links.** Work out with the formula how many links `pedidos` will have if you create three subdirectories inside it, and how many `ferreteria` will have. Create them with `mkdir pedidos/enero pedidos/febrero pedidos/marzo` and check with `stat -c '%h %n' . pedidos`. If your file system isn’t ext4, write down what you got and don’t force it into the formula.
4. **A removed file that is still open.** You’re going to create a 100 MB file. Before starting, check with `df -m --output=avail ~` that you have at least 500 MB free. Before each step, write down what you expect `df` to say:

   ```sh
   head -c 100M /dev/zero > grande.bin
   df -m --output=used ~
   tail -f grande.bin > /dev/null &
   ls -l /proc/$!/fd
   rm grande.bin
   df -m --output=used ~
   ls -l /proc/$!/fd
   stat -L -c '%i %h %s' /proc/$!/fd/3
   kill $!
   df -m --output=used ~
   ```

   `$!` is the PID of the last process you started in the background: if your shell loses it, find it with `pgrep tail`. The `used` number changes a little by itself, because other programs also write: look for the jump of about 100. The file’s descriptor may not be 3: use the one `ls -l` shows. Explain each number with the `unlink` rule.

**To pick up again:** save the outputs with your predictions next to them, and the explanation of each difference.

## 4. Tomás’s report (41 min)

Fictional case. At the hardware store, the `caja` program writes each sale at the end of `/var/log/caja.log`. It opens it only once, at startup, and doesn’t close it. So that the log doesn’t grow forever, Tomás scheduled a script that runs `mv /var/log/caja.log /var/log/caja.log.1` every night. The next morning there’s no `/var/log/caja.log`, and `caja.log.1` has, besides yesterday’s sales, today’s. Tomás wrote this report:

“1. `caja` doesn’t have permission to create files in `/var/log`: that’s why no new `caja.log` appeared. The folder needs to be given write permission.
2. Today’s sales are in `caja.log.1` because `mv` copied the file and kept copying whatever arrived while it ran.
3. The inode of `caja.log.1` is the same one `caja.log` had yesterday.
4. It’s fixed by changing the script: instead of `mv`, `cp /var/log/caja.log /var/log/caja.log.1` and then `rm /var/log/caja.log`. That way `caja` will create a new `caja.log`.”

Decide what you’d sign from the report. **Before looking for evidence**, write your prediction for each of the four statements. Then gather what supports or contradicts it from what you did in parts 2 and 3 and from a minimal test in your virtual machine. You can replace `caja` with a program that writes one line per second and doesn’t close its output, for example:

```sh
( for i in $(seq 1 30); do echo "venta $i"; sleep 1; done ) >> caja.log &
```

Hand in your verdict on each statement, what you’d do instead of Tomás’s script and which part of the case you can’t check from your virtual machine.

**To pick up again:** save your prediction, the evidence and the verdict before opening the solution.

> **Source:** the book *Operating Systems: Three Easy Pieces*, by Remzi and Andrea Arpaci-Dusseau, is only linked (no open license). The man pages are only linked. The hardware store tree and Tomás’s case are our own.
