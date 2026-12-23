---
original: 410f16efcf2a
---
# The explanation of the hardware store’s tree

Fictional case. For the server log, someone saved how the `ferreteria` folder ended up at the end of the second reading: `precios/lista.txt` has already been removed, the list stayed in `pedidos`, the symbolic link `atajo` is in `precios` and the folder `enero` is in `pedidos`. So you don’t have to go back, here are the outputs, from our own test:

```text
$ ls -ai . pedidos precios
.:
10812063 .
10812058 ..
10812066 pedidos
10812065 precios
10812064 stock.txt

pedidos:
10812066 .
10812063 ..
10812069 enero
10812067 lista.txt

precios:
10812065 .
10812063 ..
10812068 atajo
$ stat -c '%i %h %F %s %n' . pedidos pedidos/enero pedidos/lista.txt precios/atajo
10812063 4 directory 4096 .
10812066 3 directory 4096 pedidos
10812069 2 directory 4096 pedidos/enero
10812067 1 regular file 59 pedidos/lista.txt
10812068 1 symbolic link 20 precios/atajo
```

They asked for an explanation and got this one, orderly and confident. **It has three wrong statements.**

1. The `..` of `pedidos` and the `..` of `precios` show 10812063 because both point to `ferreteria`: it’s the same inode as the `.` of `ferreteria`, not a copy.
2. `ferreteria` has 4 links: its name in the directory above, its own `.` and the `..` of each of its two subdirectories.
3. `pedidos` has 3 links because it holds three entries besides `..`: `.`, `enero` and `lista.txt`.
4. `lista.txt` has a single link even though `precios/atajo` names it: a symbolic link points to a name, not to an inode, so it doesn’t enter the count.
5. `precios/atajo` takes 20 bytes because it stores a copy of the first 20 bytes of `lista.txt`, so it can show them even if the original is moved.
6. If `mv pedidos/lista.txt pedidos/lista-dic.txt` is run, `lista-dic.txt` keeps inode 10812067, and `cat precios/atajo` gives `ENOENT`.
7. If `rm pedidos/lista.txt` is run and no process has the list open, the kernel frees inode 10812067 and its bytes, because it was its last name.
8. From `pedidos`, opening `../precios/../stock.txt` works and reaches inode 10812064, that of `stock.txt`.
9. From `pedidos`, opening `lista.txt/../enero` reaches `enero`: the `..` cancels `lista.txt` and the kernel keeps looking from `pedidos`.

Before looking anything up, write down your verdict for each statement. Then look in the outputs, the reading and the man pages for what decides it. For each wrong statement, write which number or which document refutes it and the statement you would sign; if you have your virtual machine at hand, also give the minimal test that shows it. For each correct statement, point out what supports it. Save your verdict before opening the solution.
