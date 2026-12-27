---
original: 39492b2efa1f
---
# Sandbox: when the agent runs code

The lab for class 14 of Agent security. The management office Los Ceibos, the keys and the amounts are invented. There is no model: `generado.py` stands in for code written by the agent. It attempts six harmless things inside the `casa` folder, and sends nothing to the internet.

There are two routes. Both lead to the same submission.

- **With a virtual machine:** one of your own, with Debian 13, Python 3 and the `bubblewrap` package (`sudo apt install bubblewrap python3`). Everything else is done without `sudo`.
- **With saved outputs:** Python 3.9 or later, on any system. Where the practice says “run”, you read the file in `ejemplo/` named there.

1. Copy the `inicial/` folder to a place of your own, call it `encerrar` and work there.
2. Write your enclosure in `encierro.txt`: one option per line and, after `#`, the reason. Where the path of the `casa` folder goes, write `$CASA`. `correr.py` adds the program.
3. `python3 correr.py encierro.txt` runs `generado.py` and `sumar.py` with your enclosure and looks from outside at what they achieved. Linux only. It empties `casa/salida` at the start and leaves `notas.txt` as it was. It doesn't pass your real environment variables to anyone.
4. `sh check.sh FOLDER` reviews your `encierro.txt` without running anything. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What the checker expects:

- **`timeout` before `bwrap`,** with a duration of 1 to 10 seconds, and the program inside finishing too when it cuts.
- **From `casa`, only `tarea` and `salida`,** with the same path inside as outside. The output can be written to; the rest can't.
- **From the system, only programs and configuration:** `/usr`, `/bin`, `/sbin`, `/lib`, `/lib64` and `/etc`. No other folder on the disk. You can add `--tmpfs`, `--dev` and `--proc`.
- **The environment, empty,** with `--clearenv` or with `env -i`. Afterwards you can set variables that aren't keys.
- **No network,** and **a reason on every line.** It doesn't judge whether the reason is good.

The lines with `aviso` are notices, not failures. If you use an option it doesn't know, it says so: it may still work. The programs' messages are in Spanish: `bien` means the point is met, `FALLA` that it isn't, and `Todo bien.` that the options meet this whole list. It doesn't prove that the enclosure withstands any program.

## If something fails

| What you see | What to do |
| --- | --- |
| `bwrap: setting up uid map: Permission denied` or `loopback: Failed RTM_NEWADDR` | The system doesn't let `bwrap` build the enclosure. It happens on Ubuntu 24.04, where AppArmor limits it. **Don't turn that protection off:** carry on with the saved outputs |
| `No permissions to create a new namespace` | The same. It's common inside a container. Carry on with the saved outputs |
| `bwrap: No such file or directory` | The `bubblewrap` package isn't installed |
| `execvp /usr/bin/python3: No such file or directory` | A line from `base.txt` is missing, or Python isn't there |
| `can't open file` and a program's name | `$CASA/tarea` isn't inside, or it's at another path |
| `Read-only file system` when leaving the total | The output can't be written to. Look at which option you gave it and in what order |
| `correr.py necesita Linux` | It needs Linux. Carry on with the saved outputs |
| `No encontré encierro.txt` | It didn't find the file: `check.sh` takes the `encerrar` folder, not the file |

## Where the saved outputs come from

The `paso-*` and `comodidad*` files in `ejemplo/` are from a real run on 27 December 2026: Debian 13, bubblewrap 0.12.0 and Python 3.13.5, with an ordinary user. It wasn't on a virtual machine. It was in a Debian 13 container, on a computer with Ubuntu 24.04 and its kernel, 7.0. For `bwrap` to work there, the container had to be given permissions it doesn't come with: no seccomp filter, an AppArmor profile of its own and no parts of `/proc` covered. With the usual permissions, it failed. The class wasn't tested on a virtual machine.

`ubuntu-24.04.txt` is from the same day, on Ubuntu 24.04 with no container and with bubblewrap 0.9.0: there `bwrap` didn't start.

Maintenance: `sh probar.sh` tests the checker with valid enclosures and with others that don't comply, and compares what the class publishes with the saved outputs. On Linux it also runs the two steps that don't use `bwrap`. It doesn't run bubblewrap. It contains the answers: don't use it as a reference for the exercise.
