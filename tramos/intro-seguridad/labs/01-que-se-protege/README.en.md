---
original: 7936a0afeb93
---
# Bicycle workshop: investigating a folder

**You need Linux or macOS, with or without Docker.**

**Local fictional simulation.** All records are test data. The three CBU bank account codes from the generator are fictional, with both check digits invalid; do not use them for transactions. [BCRA, Comunicación A 8303](https://www.bcra.gob.ar/archivos/Pdfs/comytexord/A8303.pdf) (in Spanish): see the structure in section 1.

## Setup

From a terminal with Git, if you do not have the material yet:

```sh
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad
```

From the root of the material:

```sh
cd tramos/intro-seguridad/labs/01-que-se-protege
```

Use a new working folder. If you already made an attempt, first move `trabajo/` out of the repository to keep your answers. The generator does not replace an existing case. It draws the incidents again; there may be repeats.

### With Docker on Linux or macOS

You need Docker running. Have a connection available to download the material and build the image (base and packages); afterwards the exercise runs without an external network. Use a local location that keeps Unix permissions.

```sh
mkdir -p trabajo
docker build -t taller-cia .
docker run --rm -it --network none --user "$(id -u):$(id -g)" -v "$PWD/trabajo:/taller/trabajo" taller-cia
```

If you use [rootless Docker](https://docs.docker.com/engine/security/rootless/uid-gid-mapping/) or [rootless Podman](https://docs.podman.io/en/latest/markdown/podman-run.1.html) with the default mapping on Linux, leave out `--user "$(id -u):$(id -g)"` when running the image. In that case, user 0 in the container corresponds to your user on the machine. Passing the machine's identifiers may cause `Permission denied` when writing to `trabajo/`.

Continue in the container's terminal. To read the linked manuals, use your computer's browser. [Docker, none driver](https://docs.docker.com/engine/network/drivers/none/): check which internal connection remains.

### Without Docker

From the lab folder, use Bash, tar, gzip, awk, sed and sha256sum (or `shasum -a 256` on macOS). You do not need to change permissions or use administrator privileges.

## Investigate

Type each command yourself. Before looking at each output, write down what you expect to find; then compare and explain the differences. For each finding keep the file, command, relevant output, what it proves and what it does **not** prove.

```sh
bash preparar.sh
cd trabajo/archivos
pwd
ls -l
ls -l copias
```

Before going on, predict what `pwd` would show if you went into `copias`. Try it with `cd copias`, check the path with `pwd` and go back with `cd ..`.

> **Source:** adapted from [The Unix Shell: Navigating Files and Directories](https://swcarpentry.github.io/shell-novice/02-filedir.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the walkthrough was reduced to two folders of the workshop; educational material © [The Carpentries](https://carpentries.org/).

Each CSV file in the workshop is a table saved as text: each line is a row and commas separate the columns.

A SHA-256 hash is a value computed from the content of a file. If the hash changes, the content does not match the reference one. At closing time, the hashes were saved in `SHA256SUMS` and copies in `copias/`. For this exercise, trust the list of hashes. Nobody authorized later changes.

1. **Change.** Run `cat SHA256SUMS` to see the list. Look for the [sha256sum](https://man7.org/linux/man-pages/man1/sha256sum.1.html) option to check a list. If you use `shasum -a 256`, add the same option. Record the name that does not match.
2. **Exposure.** The three CSVs are internal. Only their owner should be able to read and write them (`-rw-------`). Look for read access also for group and others (`-rw-r--r--`). The schedule is public. Consider the first ten characters, not the suffixes. [chmod](https://man7.org/linux/man-pages/man1/chmod.1.html): compare the permissions. We assess the file's mode, not whether someone could traverse the directory or whether they read it.
3. **Recovery.** Try `tar -tzf copias/costos.tar.gz` and repeat with each copy separately. [tar](https://man7.org/linux/man-pages/man1/tar.1.html): see how to list the content. Record the read error of one copy. If the copy of the modified CSV is readable, look in that manual for how to combine the extract operation (`--extract`) with `--to-stdout` to see the content in the terminal. Compare it with `cat nombre.csv`, using the real name. Do not overwrite the original. Listing another copy without errors does not guarantee a complete restore.

If the three CSVs show identical permissions, stop and check the file system. Do not change the permissions to force the result.

## Check

On your computer, open `trabajo/respuestas.txt` with a text editor, without changing the labels. After `integridad=` and `exposicion=` write a name with the `.csv` extension on each line (they may be the same); after `copia=`, a name ending in `.tar.gz`. Save. **Before running `check.sh`**, write down whether you expect it to accept the set and what evidence supports each name. From `trabajo/archivos`:

```sh
cd ../..
bash check.sh
```

Compare the message with your prediction. If it differs, explain what you would review before trying again. The checker compares names; it does not evaluate your reasoning. If you used Docker, leave with `exit`. The results stay in `trabajo/`. For maintenance, `bash probar.sh` tests an independent temporary attempt.
