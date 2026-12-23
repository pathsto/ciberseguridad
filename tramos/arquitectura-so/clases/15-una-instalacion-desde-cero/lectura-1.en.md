---
original: 1b9afe13ce0e
---
# Another machine is another question

## “It works here” isn’t proof

Fictional case. Marta’s nephew runs class 14’s three scripts on the hardware store’s server. 2 says `igual` (“same”) three times and 3 ends in `listo` (“done”). “With this I can set up another server whenever I like,” he says. The following week he installs Debian on a second virtual machine, copies the scripts and runs the second one:

```text
$ sudo ./2-sitio.sh / 8080; echo "salida: $?"
./2-sitio.sh: falta /srv/ferreteria/precios, o no la puedo ver. No cambié nada.
salida: 1
```

It says that `/srv/ferreteria/precios` is missing, or that it can’t see it, and that it changed nothing. `salida` is the exit code.

The script didn’t break: it did what it had to do. What failed is the idea that the three scripts were **everything** that was needed. On the first machine, the folder had been there since class 9. Nobody looked at it again, because it was always there.

Repeating on the same machine answers one question: does running it again leave the same thing? Setting up another one answers a different one: **is what’s written enough**, or did the result depend on something the first one already had?

## Which second machine is any use

Not just any machine answers the second question. What matters is what it comes with:

| Where you test | What it brings from the first one | What it can show |
| --- | --- | --- |
| The same one, again | Everything | That it can be repeated |
| A clone made today | Everything: the disk is a copy | That the clone boots and keeps working |
| A snapshot of the first one, from before nginx was installed: a saved state you can go back to | The class 9 folder, the accounts, whatever you’d installed before | That it’s enough **from there on** |
| A new installation | Nothing, except what you choose the same way when installing | That what’s written is enough, starting from a freshly installed Debian |

The last one costs the most and says the most. The one before it is halfway: it’s useful if you write down where it started from. A clone looks like another machine, and for this question it’s the same one.

You can start even more cheaply, in a folder that imitates a freshly installed machine. It finds the requirements and the order, which are a good part of the problems. It says nothing about apt, nginx or systemd.

## A worked case: what depended on the first one

The nephew makes a list of what the first machine already had and nobody had written down as a step:

| What the first one had | What happens on a new one | Where it shows |
| --- | --- | --- |
| `/srv/ferreteria/precios`, since class 9 | It isn’t there | In 2, before anything changes |
| `lista.txt` inside | It isn’t there | Not until 3: 2 looks at the folder, not at the list |
| Folders set to 751 and 755 | They end up however the account that makes them creates them | In 3, with a 403, **if they ended up closed to the other accounts** |
| nginx and curl already installed | They have to be downloaded | In 1, if there’s no network |
| The scripts with execute permission | It can get lost when they’re copied | Before the script’s first line |
| 8080 with no other site | There may be another one | **Maybe nowhere** |

1. **One row can hide another.** 2 stops at the first missing folder. On a new machine `/etc/nginx/sites-available` isn’t there either, if 1 hasn’t been run, and the message doesn’t say so. One missing requirement doesn’t prove it’s the only one.
2. **Not everything shows up where the cause is.** The list is missing from the start and it shows at the end. The step that fails is the first one that **needed** what wasn’t there.
3. **The last row is the worst.** If another site answers on the same port and also has a `lista.txt`, all three scripts exit with 0. Reading 3 comes back to this.

`ORDEN.md` did name the folder and the permissions, under “Before starting.” But it said they had to be there, not how to put them there. On the first machine, that line was read and passed over.

## Dependencies that are a name

There’s another kind of dependency that isn’t a missing file but a piece of data about the first machine written inside the script: its name, its network address, the folder of whoever wrote it. Class 14’s three scripts have none. You find them by reading: `hostname`, `/home/`, an address other than `127.0.0.1`. On the machine where it was written, that piece of data is always right.

Before going on, without going back to the table: if the nephew now creates the empty folder and runs 2 again, without having run 1, what will it say?

> **Source:** what a clone copies and what a snapshot saves, from “Cloning a Virtual Machine” and “Snapshots” in the [VirtualBox manual](https://www.virtualbox.org/manual/topics/working-with-vms.html), which is only linked. The message from `2-sitio.sh` is the one in class 14; it was observed in a test folder, without `sudo`, and is shown here with the path it would have on the server. The case and the tables are our own. Nothing in this class was run on a second virtual machine.
