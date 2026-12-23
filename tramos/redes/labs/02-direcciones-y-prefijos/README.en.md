---
original: f9eb19552215
---
# Dividing a block of addresses

A short Python program that says whether an address plan meets a case's conditions. It opens no connections, doesn't change your machine's network and needs neither administrator permissions nor internet access. Both cases are fictional.

You need Python 3.7 or newer. For `preparar.sh` and `check.sh`, you also need Bash.

From the root of your copy of the path:

```sh
cd tramos/redes/labs/02-direcciones-y-prefijos
python3 --version
bash preparar.sh
```

`preparar.sh` creates the `trabajo/` folder with one file per case. In each one, write one line per network, with the name, a space and the network with its prefix. The names and the number of machines are in `casos/`.

To check one plan:

```sh
python3 reparto.py casos/escuela.txt trabajo/escuela.txt
```

To check both:

```sh
bash check.sh
```

The program's messages are in Spanish:

- **`bien`** (fine) on each network and «El reparto cumple las cuatro condiciones» (the plan meets the four conditions): it exited with 0. It may not be the same plan as the one in the solution: more than one is valid.
- **`MAL`** (wrong): the line says which network and which condition fails: «no está alineada» (not aligned), «no entra en el bloque» (doesn't fit in the block), «no alcanza» (not enough addresses) or «se pisan» (they overlap). It exited with 1.
- **Any other message**: it couldn't read a file or a line. It exited with 2. Check the file name and that each line has two parts.

A plan that meets the conditions says nothing about how the machines on a network are configured: the program only reads your file.

If you don't have Bash, create `trabajo/escuela.txt` and `trabajo/cooperativa.txt` with an editor and run `reparto.py`. On Windows the command may be `py` instead of `python3`.

To start again, move `trabajo/` somewhere else and run `preparar.sh` again.

## Maintenance

`bash probar.sh` solves both cases in a temporary folder, tests that several valid plans are accepted and that each condition fails separately. It doesn't touch `trabajo/`.
