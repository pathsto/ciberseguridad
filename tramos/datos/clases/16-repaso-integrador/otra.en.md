---
original: 630e98814562
---
# Another database, another day

**No help**, except your own notes and the manuals for the form of a command. Leave at least two days after the practice. The program is the same, and the data, the faults, the permission and the copy change. Renata’s rules and what each role needs are the same: they’re in the practice.

1. **Put the earlier database away and set up the new one:**

   ```sh
   cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
   bash servidor.sh parar
   mv trabajo trabajo-1
   bash preparar.sh 2
   ```

   If you didn’t use the server, skip the second line. Database **2** has a written solution and saved output. For more rounds use any number you like; `check.sh` checks them all.

2. **The data (25 min).** Run your queries from last time. Before that, write which lines you expect to change. Diagnose, repair and check, writing what you expect before each change. Be careful about copying the earlier repair: something else may be missing.

3. **The permissions and the copy (25 min).** With the virtual machine, `bash servidor.sh iniciar`, `. trabajo/entorno` and parts 4 and 5 of the practice. Without it, `guardado/2/1-permisos.txt`, `2-intentos.txt` and `3-copia.txt`; the `REVOKE` goes on paper. This copy doesn’t behave like the other one: before repeating a command, read the whole message.

4. **Wrap up (10 min).** `bash check.sh` and, with the virtual machine, `bash check.sh postgres`. Write what can’t be known this time and what you did differently.

**If something fails:** if `mv` says that `trabajo-1` already exists, use another name. If `psql` doesn’t connect, load `. trabajo/entorno` again: each database has its own.

**To pick up again:** keep the `dictamen` and the comparison with the first time.

> **Source:** the case, the data and the programs are our own.
