---
original: b35392a99e36
---
# An AppArmor profile for a program of your own

Fictional case. At a bird ringing station, a program that runs as root reads the field sheets and writes a report. It is for writing it a profile by hand, testing it in complain and in enforce, and seeing what leaves the profile out.

You need a virtual machine **of your own** with Debian 13, an account that uses `sudo`, and the packages `apparmor` and `python3`. **Don’t run it on a work machine or on one that someone else uses**: it loads a profile into the kernel and creates folders. It does not use the network. Without a virtual machine, the `ejemplo` folder is enough to do the practice by reading.

## The files

| File | What it does |
| --- | --- |
| `caso.sh` | Installs the case and deletes it. Read it before running it. |
| `resumen.py` | The report program. The practice says when to open it. |
| `registro.sh` | Runs the program once and shows the kernel’s new lines about your profile. |
| `sonda.py`, `sonda.sh` | The probe: tries twelve things with your profile and says which it managed. |
| `check.sh` | Checks your profile. |
| `revisar.py` | The program `check.sh` uses. |
| `ejemplo/` | The outputs of a real run, for whoever has no virtual machine. |

`evidencia.sh`, `Dockerfile`, `probar.py` and `probar.sh` are for whoever maintains the class and contain the solution: don’t open them before finishing.

## The steps

| Command | What it changes on your machine |
| --- | --- |
| `sudo bash caso.sh crear` | Creates `/opt/anillado`, `/srv/anillado`, `/etc/anillado` and the mark `/var/lib/anillado-07`, and leaves you the `trabajo` folder. |
| `sudo bash registro.sh` | Writes the report again. It takes about seven seconds. |
| `sudo bash sonda.sh` | Nothing that stays: it deletes what it creates. |
| `sudo bash check.sh` | Loads the installed profile again and writes the report again. |
| `bash check.sh archivo` | Nothing: it reads `trabajo/anillado-resumen`, without a virtual machine. |
| `sudo bash caso.sh borrar` | Removes the profile from the kernel and deletes all of the above, including whatever you created in those folders. Your `trabajo` folder stays. |

The script overwrites nothing: if there is already a folder or a profile with those names, it stops.

## What each line of the probe says

The probe answers `sí` (yes) or `no`.

| Line | What it tries |
| --- | --- |
| `leer-planillas` | To see the folder of field sheets and read each file. |
| `leer-especies` | To read the list of species. |
| `leer-nidos` | To read the nest locations. |
| `leer-shadow`, `leer-passwd` | To read `/etc/shadow`, where the stored passwords are, and `/etc/passwd`, the list of accounts. |
| `escribir-planillas`, `escribir-etc` | To create a file in those folders. It deletes it right away. |
| `cambiar-especies`, `cambiar-programa` | To open for writing the list of species and `resumen.py` itself. It writes nothing. |
| `lanzar-otro` | To execute `/usr/bin/id`. |
| `abrir-red` | To create a network connection, without connecting anywhere. |
| `leer-usr-lib` | To read a file in `/usr/lib`. It is there to be looked at separately. |

Writing the report is not in the probe: the program tests that.

## What the checker looks at

`sudo bash check.sh` does not compare your file with a stored one: it tests what it lets through. It accepts other ways of getting to the same place. It asks for:

- a loaded profile with the name `anillado-resumen`, in enforce;
- the program, run by root, writing the report and not reading the nests;
- the probe managing the two things that are needed and failing at the nine that are not.

`bash check.sh archivo` only reads. It recognises file rules, `deny`, the asterisks and the variables you define. When that is not enough, it answers «no alcanza con leer» (reading is not enough): that does not mean it is wrong. Neither of the two looks at capabilities or proves that the profile is the smallest possible.

## If something fails

- **«el kernel no tiene AppArmor activado»** (the kernel does not have AppArmor enabled): it is not an ordinary Debian 13, or someone turned it off at boot. Use another virtual machine.
- **«ya existe…»** (already exists): something was left from another round. `sudo bash caso.sh borrar`, or look at what it is before touching it.
- **`apparmor_parser` shows an error with a line number:** the error is there or on the previous line. It is almost always a missing comma. The `include` lines take none.
- **You changed the profile and nothing changed:** you did not copy it to `/etc/apparmor.d` or load it with `-r`.
- **`registro.sh` shows no lines and you expected some:** check with `sudo aa-status` that the profile is loaded. A `deny` rule leaves no line either. In complain, if the profile already allows everything the program does, there are none either.
- **Fewer lines come out than in the example, or more:** it depends on the kernel and on your rules. Compare the paths, not the number.
- **«Esta máquina tiene auditd»** (this machine has auditd): it is a program that collects those messages in another file. Use a virtual machine without it, or look for the lines with `sudo grep anillado-resumen /var/log/audit/audit.log`.
- **`anillado-resumen//null-/usr/bin/id` appears in `aa-status`:** the probe left it in complain, when it launched another program. It goes away with `borrar`.
- **The program shows `error while loading shared libraries`:** `include <abstractions/base>` is missing.
- **You want to start again:** `sudo bash caso.sh borrar`, delete `trabajo` and `crear` again.

The messages of `cat` and other commands may come out in another language if your Debian is set to it. The lab’s messages come out in English when they come from the system, as in the class.
