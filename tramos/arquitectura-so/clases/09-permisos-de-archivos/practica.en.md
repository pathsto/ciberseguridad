---
original: 7d430bd84d87
---
# Three accounts and a tree of permissions

**Help allowed: documentation** in parts 1 to 3: the book, the Debian handbook and the man pages (`man chmod`, `man 7 path_resolution`, `man 2 unlink` or man7.org). In part 4, **no help** for the predictions and the ruling: what you gathered in the earlier parts and what you saw in the class. Everything is free and needs no account: the texts are open on the web and everything else runs in your virtual machine.

**Before checking**, write down what you expect: whether it works and, if not, which error and at which component of the path. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t. What you do in parts 2 and 3 goes into the stage’s server log: keep it.

## 1. The book (25 min)

1. **Before opening anything**, write in your own words what you think it takes to remove another account’s file, and what the `x` means on a folder.
2. Open chapter 39 of [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) at §39.16, “Permission Bits And Access Control Lists” (pages 22 to 24 of the PDF). Write down, with the page: what the ten characters of `-rw-r--r--` show, why `chmod 600` gives `rw-------` (the book talks about combining bits 4 and 2), what happens to `./hello.csh` after `chmod 600` and what the book says about the `x` on a directory.
3. In the same section, read the box “Superuser For File Systems” and write down why the authors say root is a risk. Also read what an access control list adds compared with the three classes.
4. Open §9.3.1 of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/stable/sect.rights-management.html), in English. Compare what it says about a directory’s `x` with what the book says: what does it add about crossing a directory that can’t be read?
5. Compare with your answer to point 1: mark what held up, what changed and with which sentence.

**To pick up again:** keep your earlier answer together with the notes, with their section and page.

## 2. Three accounts on your machine (45 min)

Start the Debian virtual machine from class 3. You’re going to create accounts: you need `sudo`. If your account can’t use it, log in as root with `su -` and, in everything that follows, replace `sudo -u tomas <command>` with `runuser -u tomas -- <command>` and drop the leading `sudo`.

1. Create the three accounts and the group, and the class’s tree:

   ```sh
   sudo adduser --disabled-password --comment "" marta
   sudo adduser --disabled-password --comment "" tomas
   sudo adduser --disabled-password --comment "" lucia
   sudo addgroup ferreteria
   sudo adduser marta ferreteria
   sudo adduser tomas ferreteria
   sudo mkdir -p /srv/ferreteria/precios /srv/ferreteria/pedidos
   printf 'tornillos 40\ntuercas 25\n' | sudo tee /srv/ferreteria/stock.txt
   printf 'martillo 9800\npinza 4500\ndestornillador 3200\n' | sudo tee /srv/ferreteria/precios/lista.txt
   printf 'marta 900000\ntomas 750000\n' | sudo tee /srv/ferreteria/sueldos.txt
   sudo chown -R marta:ferreteria /srv/ferreteria
   ```

   The accounts have no password: you can’t log in with them, only use them with `sudo -u`. Look at which groups each one has with `id marta`, `id tomas` and `id lucia`.
   `adduser` may show `usermod: no changes`: it isn’t an error.
2. Set the class’s permissions with `sudo chmod` in octal: `/srv/ferreteria` to 751, `stock.txt` to 664, `sueldos.txt` to 600, `precios` to 755, `lista.txt` to 644 and `pedidos` to 770. **Before running it**, write down what you expect `ls -l /srv/ferreteria` to show with your own account, without `sudo`. Run it and explain the result with `ls -ld /srv/ferreteria` and `id`: which class of permissions does your account get? Then check the permissions with `sudo ls -l /srv/ferreteria` and `sudo stat -c '%A %a %U %G %n' /srv/ferreteria /srv/ferreteria/precios/lista.txt`.
3. **The table, before testing.** On paper, build a table with one row per operation and one column per account, and write in each cell “yes” or the error you expect:
   - read `stock.txt`; add a line to it; remove it;
   - read `sueldos.txt`;
   - list `/srv/ferreteria`;
   - read `precios/lista.txt`;
   - create a file in `pedidos`.
4. Check each cell with `sudo -u <account>`, from your account, for example:

   ```sh
   sudo -u lucia cat /srv/ferreteria/stock.txt
   sudo -u lucia bash -c "echo 'clavos 70' >> /srv/ferreteria/stock.txt"
   sudo -u tomas rm -f /srv/ferreteria/stock.txt
   sudo -u tomas touch /srv/ferreteria/pedidos/prueba.txt
   ```

   If something got removed when you didn’t expect it, create it again with the commands from points 1 and 2 and write it down.
5. Pick two cells with “Permission denied” and look with `strace -e trace=openat` or `-e trace=unlinkat` at which call failed and with which path. For each one, show with `namei -l` at which component it was decided and which letter was missing.

**To pick up again:** keep the table with your predictions, the outputs and the two traces.

## 3. Changing permissions (45 min)

Before each command, write down what you expect. After each point, put what you changed back as it was in part 2.

1. **A single class.** As Marta, remove the owner’s write permission: `sudo -u marta chmod u-w /srv/ferreteria/stock.txt`. Try adding a line as Marta and as Tomás. Explain the result with the kernel’s rule. Then try `sudo -u marta chmod u+w /srv/ferreteria/stock.txt`: why does it work, if Marta couldn’t write the file?
2. **Reading without going through and going through without reading.** Set `precios` to 754 and try, as Lucía, `ls`, `ls -l` and `cat` on `precios/lista.txt`. Then set `precios` to 751 and repeat. Build a table of what the `r` alone allowed and what the `x` alone allowed.
3. **Removing without being able to write.** As Marta, create `pedidos/proveedor.txt` and leave it at 440:

   ```sh
   sudo -u marta bash -c "printf 'Bulonera Sur\n' > /srv/ferreteria/pedidos/proveedor.txt"
   sudo -u marta chmod 440 /srv/ferreteria/pedidos/proveedor.txt
   sudo ls -l /srv/ferreteria/pedidos
   ```

   Notice which group it ended up with. Try, as Tomás, adding a line to it and then removing it with `strace -e trace=unlinkat rm -f`. Explain with the permissions of which folder each thing was decided.
4. **The `t`.** Look at `ls -ld /tmp`. As Tomás, create `/tmp/notas-tomas.txt` with permissions 666; as Lucía, try to remove it with `strace -e trace=unlinkat rm -f`. Write down which error it gives and look up in [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), section “Errors,” which condition explains it. At the end, remove it as Tomás.
5. **Owner and mask.** As Marta, try `chown tomas /srv/ferreteria/stock.txt` and write down the error. Then, as Tomás, create a file and a folder in `pedidos` (`touch` and `mkdir`) and look with `sudo ls -l /srv/ferreteria/pedidos` at the permissions they were born with. Look up in [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html) why they aren’t born with 666 and 777, and check it with `sudo -u tomas bash -c umask`.

**To pick up again:** keep each prediction with its output next to it and the explanation of each difference.

## 4. The nephew’s plan (43 min)

Fictional case. Marta wants Lucía, the accountant, to be able to read `precios/lista.txt` and to have a folder of her own, `/srv/ferreteria/contable`, to leave her balance sheets, which Tomás must not see or remove. Later on, Lucía may also need to see `pedidos`. The nephew wrote this plan:

“1. For Lucía to read `precios/lista.txt`, the others have to be given read permission on the file. The permissions of `/srv/ferreteria` and of `precios` don’t count, because Lucía isn’t going to open folders: she’s going to open a file.
2. Marta creates `contable` with `mkdir` and hands it to Lucía with `chown lucia contable`, without `sudo`, because Marta is the owner of `/srv/ferreteria`.
3. With `contable` belonging to Lucía and at 700, Tomás won’t be able to list it or remove what’s inside, even though he’s in the `ferreteria` group and has write permission on `pedidos`.
4. For Lucía to see `pedidos`, I add her to the `ferreteria` group and check it right away in the terminal where she’s already working. That gives her nothing but `pedidos`.”

Decide what you would sign in the plan. **Before looking for evidence**, write your prediction for each of the four statements. Then gather what supports or contradicts it from what you did in parts 2 and 3 and from a minimal test on your virtual machine. For statement 4 you need a session of Lucía’s opened before adding her to the group: you can give her a password with `sudo passwd lucia` and log in on another console with `su - lucia`. If you do, lock the password at the end with `sudo passwd -l lucia`.

Hand in your ruling on each statement, the plan you would sign instead, with the commands, and which part of the case you can’t check from your virtual machine.

**To pick up again:** keep your prediction, the evidence and the ruling before opening the solution.

> **Source:** the book *Operating Systems: Three Easy Pieces*, by Remzi and Andrea Arpaci-Dusseau, is only linked (no open license). *The Debian Administrator’s Handbook*, by Raphaël Hertzog and Roland Mas, is linked in its English edition, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The `adduser` options come from [adduser(8)](https://manpages.debian.org/trixie/adduser/adduser.8.en.html), from Debian 13, and `runuser`, from [runuser(1)](https://man7.org/linux/man-pages/man1/runuser.1.html); the man pages are only linked. The accounts, the tree and the nephew’s plan are our own.
