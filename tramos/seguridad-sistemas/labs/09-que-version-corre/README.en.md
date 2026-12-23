---
original: d94f9891c758
---
# Which version is running

You check the signature of a Debian index, decide in eight cases whether a flaw reaches the installed version, and replace a program while it’s running. The cases are from a fictional beekeepers’ cooperative, with invented programs and flaws. The signature and `/proc` are your own machine’s.

You need a virtual machine with Debian 13 and Python 3 (`sudo apt install python3`). You work with your own user, inside `trabajo/`: nothing changes the system’s files. Without a virtual machine, the practice has the saved outputs.

## The files

| File | What it does |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with the eight cases and your answer sheet |
| `check.sh` | Checks the signature, the cases and the process. It doesn’t give the answers |
| `comprobar.py` | Used by `check.sh` |
| `casos.py` | Builds the cases. Open it after answering |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
bash check.sh firma
bash check.sh versiones
bash check.sh proceso
```

`bash check.sh`, with nothing else, checks all three parts. It answers `bien` (right), `REVISAR` (look again) or `NO PUDE` (I couldn’t check): the last one, when something needed for the check is missing. `bash preparar.sh 8` always builds round 8. To start another, rename `trabajo/`.

## If something fails

- **`cp: cannot stat '/var/lib/apt/lists/…'`**: your machine hasn’t downloaded the index yet, or the branch is another one. Run `sudo apt update` and look at the names with `ls /var/lib/apt/lists/`.
- **`cp: target … Not a directory`**: there are two indexes for that branch, from two mirrors. Copy just one, with its full name.
- **`sqv: command not found`**: it isn’t Debian 13, or `apt` uses another program. Check with `cat /etc/os-release`.
- **The untouched index doesn’t verify**: copy it again. If it carries on, run `sudo apt update` and read the message: `apt` does the same check.
- **`apt-get download` can’t find the package**: you need a connection. Without one, carry on with the saved outputs and write “read”.
- **`$pid` is empty or belongs to another process**: the variable only lasts in the terminal where you saved it. `pgrep -f programa/balanza` shows the numbers of the ones that are running.
- **`check.sh proceso` names a process you didn’t expect**: a `balanza` was left from before. Close it with `kill` and its number.
- **`Text file busy`**: you wrote over a program that’s running. Copy it under another name and replace it with `mv`.

When you finish, close the balanza with `kill $pid` and delete `trabajo/`.

## Maintenance

`bash probar.sh` does the practice in a temporary folder and tests the checker with work that’s valid and work that isn’t. On Ubuntu it uses a key and an index made for the occasion. With the `Dockerfile`, CI repeats it on Debian 13, with the real index, keys and `sqv`, and looks at what `apt` leaves in use when it replaces a program and a library. Learners don’t need Docker.
