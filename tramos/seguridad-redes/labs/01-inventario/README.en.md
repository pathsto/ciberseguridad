---
original: 75e3a5f3c687
---
# The trout farm inventory

Fictional case. The files of a made-up network, a trout farm’s, for building its inventory; a checker that compares it with those files, and a new randomly drawn network to do it again. Everything happens in files: it opens no connections, tests no host and needs no administrator permissions.

You need Python 3.8 or newer and, for the short scripts, Bash. On Windows the command may be `py` instead of `python3`.

```sh
cd tramos/seguridad-redes/labs/01-inventario
bash preparar.sh
```

Without Bash: `python3 red.py armar`.

| File | What it is |
| --- | --- |
| `red/` | The class network: plan, tasks, each host’s `ss`, DHCP leases, neighbours and connection attempts. You don’t need to change anything there. |
| `trabajo/inventario.txt` and `trabajo/hallazgos.txt` | You fill these in, for the class network. |
| `trabajo/ronda/` | A new network, with the same files and its own two to fill in. |
| `red.py` | Builds the new network and compares. It has no answers written down: it gets them from the files. If you read it before you finish, you’ll see how it’s solved. |

To check:

```sh
bash check.sh          # the class network
bash check.sh ronda    # the new network
```

Without Bash: `python3 red.py revisar clase` and `python3 red.py revisar ronda`.

- **`Todo coincide con los archivos.`** (everything matches the files): it exited with 0.
- **`MAL`** (wrong): it says which line doesn’t match, without giving the answer. It exited with 1.
- **Any other message**: a file is missing or a line couldn’t be read. It exited with 2.

The checker’s messages are in Spanish. The ones you’re most likely to see: `sin anotar` (not written down), `el alcance no coincide` (the reach doesn’t match), `las tareas no coinciden` (the tasks don’t match), `el dueño no es` (that isn’t the owner), `está dos veces` (it’s there twice), `falta completarlo` (still to fill in) and `revisá en qué dos archivos` (check in which two files).

You can write the port as `tcp/22` or `22/tcp`, the tasks go in any order, and capitals and accents don’t matter. The reach can be `red` or `network`, and an unused service, `nadie` or `nobody`. For the files, the name is enough: `ss/archivos.txt`, `archivos.txt` or `archivos`.

If everything matches, your inventory says the same as the files. It doesn’t say that the plan is true or that the task list is complete.

`bash preparar.sh 7` always builds the same network, number 7. To start over, rename `trabajo/` and run `preparar.sh` again.

## Where the files come from

They are made up. The `ss` columns and the messages from `nc` and `ip neigh` copy the format those programs gave on Debian 13 (iproute2 6.15.0 and netcat-openbsd 1.229). The leases use the format `dnsmasq` writes. The addresses are private and the MACs start with `02`, which marks an address set by hand and not by a manufacturer.

## Maintenance

`bash probar.sh` solves the class network, tries other valid ways of writing the same thing and twenty-two mistakes, and solves thirty-one new networks with another program. If `ss` and `nc` are present, it also checks that their format is still the one in the files, with its own port on `127.0.0.1`. It works in a temporary folder and doesn’t touch `trabajo/`.
