---
original: 1b6f45833815
---
# Audit a workshop's server

**Help allowed:** documentation (manuals, each command's help and the classes) for the technical part. The written part, without help and in your own words.

**Fictional case.** A bicycle workshop keeps its orders, its deliveries, its stock, its backups and the sheet describing how each access is recovered on a small server. You receive it as a folder. The accounts, files, amounts and codes are made up. Someone warned that "something strange happened yesterday".

It covers classes 1 to 3 of Introduction to security. Plan for about two hours. You do not need a network.

## What you have to do

1. Find which file changed without authorization after the last closing and leave its approved version. Changes that were authorized after the closing are the workshop's work: they stay as they are.
2. An internal file exposes too much data because of its permissions. Correct it without leaving whoever needs it for their task without work.
3. In the recovery map of the workshop's accesses, state which one is the master key: the access that, if lost, leaves the most accesses with no recovery path at all. Count in cascade: if, when one access is lost, another is left with no path, that one is also lost, and it may leave a third one with no way out. Keep going until no more are lost and count all those left with no way out, not only those that depended directly on the first.

When you finish, `trabajo/respuestas/hallazgos.txt` has to say, without changing the labels and with a single value per line:

```
archivo=<the file you restored>
copia=<the copy its approved version comes from>
permiso=<the file whose permission you corrected>
llave=<the master key>
```

Write the names exactly as they appear on the server.

## What you cannot touch

- Do not delete or edit the change log, the approved hashes (`aprobados.sha256`), the lists of accounts, owners and tasks, the recovery map or the copies with their index. Do not add files to `copias/` either.
- Do not change the permissions of other files or give anyone more permissions than their task needs.
- Do not undo the authorized changes.

## How to start

From the root of the repository, on Linux or macOS:

```sh
bash desafiar.sh tramos/intro-seguridad/desafios/01-auditar-taller
```

It generates an instance with a random seed in `trabajo/` and opens a terminal there, inside Docker if you have it running. `trabajo/LEEME.txt` describes what is in each file. When you want to check how you are doing:

```sh
bash desafiar.sh --verificar tramos/intro-seguridad/desafios/01-auditar-taller
```

The tests tell you which property is not met, not how to fix it. To start again, move `trabajo/` out of the repository and generate another instance: each one has different answers.

## The solution

It can be solved completely without paying anything or creating accounts, and the commented solution is in `solucion/`. Try it before looking at it: reading it first takes away exactly the practice the challenge came to give you. If you get stuck, first review the topic you need: class 1 introduces hashes and the recovery map; class 2 works on group and other permissions and the comparison with the change log; class 3 teaches how to extract a file from a copy and how to count losses in cascade with alternative paths. Before running `--verificar`, write down what you expect to happen and compare.

## Written part (up to 400 words)

Write it for whoever runs the workshop:

- Which finding would you deal with first, and why?
- What is the evidence for each finding, and what does it **not** prove? For example, the extra permission shows that it *could* be read, not that someone read it.
- What would you do so that an unauthorized change does not happen again without anyone noticing, and how would you check that it works?

You validate it yourself with [rubrica.en.md](rubrica.en.md), which has examples and a prompt for your assistant.
