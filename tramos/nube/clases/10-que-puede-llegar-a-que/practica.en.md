---
original: fd7db46bd7e6
---
# Twelve connections and two rules (150 min)

The practice adds up to 150 minutes in six parts. They are two halves: predicting and programming (parts 1 to 3), and correcting and deciding (4 to 6). **You can stop after part 3 and go on another day.** Everything stays in `trabajo/` (work).

**Help allowed: documentation** in parts 1, 3 and 4: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2, 5 and 6, **no help**: your notes, these instructions and the files. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The networks are files on your computer: no program opens a connection. The internet addresses are reserved for examples.

## 1. Two pages (20 min)

1. On [Google's page about firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls), read “Specifications”, “Priority” and “Source and target filtering by service account”.
   - Can a rule apply to in and out at once? What happens with the replies of an allowed connection?
   - A rule with priority 900 allows and another with 1000 rejects the same thing. Which one applies? And if both had 1000?
   - Does it matter which is more specific?
   - A rule names a service account, and someone later creates a machine with that account. Does it apply to it?
   - Who can change a network tag? What else is needed to give a machine a service account?
2. On [the routes page](https://docs.cloud.google.com/vpc/docs/routes), read the beginning and “Routing in Google Cloud”.
   - Which two things make up a route? Which physical device holds them?

Copy the short sentence you rely on. If a page doesn't open, go on with the other and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. Twelve predictions (30 min)

**No help.** The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries (the Red, for short), has five machines in the cloud. It is 14 April 2027. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. Nahuel gives you the network in a file.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/10-que-puede-llegar-a-que
   python3 redes.py preparar en
   python3 redes.py ver calafate
   ```

   On Windows, the command may be `py` instead of `python3`; we haven't tested it there. `ver` (see) shows subnets, machines, routes, rules and the twelve connections. You can also open `calafate/red.json`. The files are in Spanish; the README has a short glossary.
2. These are the rules of the game. The first line of `ver` says what happens if no rule applies.
   - Inside the network, private addresses are used.
   - You write down **the first thing missing**, in this order: public address, route, permission.
   - The route is needed at both ends that are machines in the network.
   - For permission, look first at out from the machine that starts and then at in to the one that receives.
   - The smallest number decides; in a tie, the one that rejects.
   - `203.0.113.24` is the address the library goes out to the internet with. `192.0.2.77` is just anyone. `192.0.2.200` is an outside service.
3. Draw the three subnets with their machines. Then complete `trabajo/predicciones.csv`:

   | Column | What goes in it |
   | --- | --- |
   | `result` | `gets there`, `no public address`, `no route` or `no permission` |
   | `rule` | If it gets there or permission is missing, the one that decides, like `r-3`, or `none` if it was the default. If it gets there between two machines, the inbound one. If something else is missing, leave it empty |
   | `explanation` | Empty, for now |

   **Mark the three you are least sure of.**

Don't check it yet: first you are going to write the program.

**To resume:** keep `trabajo/`.

## 3. The function that answers (45 min)

Open `trabajo/alcance.py` (reach). It has four gaps: each one says `raise NotImplementedError`, and that line is replaced with your code.

| Gap | Function | What it returns |
| --- | --- | --- |
| 1 | `contiene(rango, direccion)` | `True` if the address is inside the range |
| 2 | `hay_ruta(red, maquina, direccion)` | `True` if any route valid for the machine's subnet contains the address |
| 3 | `decide(reglas)` | From a list of rules already about this connection, the one that decides. `None` if the list is empty |
| 4 | `contestar(red, desde, hacia, puerto)` | The result and the rule. Step 1 is already there; the route and the permission are missing |

- `ipaddress` comes with Python. `ip_address("10.20.1.10")` is an address, `ip_network("10.20.1.0/24")` is a range, and `in` asks whether one is in the other. See [Networks as containers of addresses](https://docs.python.org/3/library/ipaddress.html#networks-as-containers-of-addresses).
- A route is a dictionary with `destino` (destination) and `subredes` (subnets), which is a list. A machine has `subred`. A rule has `prioridad` and `accion`, which is `permitir` (allow) or `rechazar` (reject).
- In `contestar`, `partes` is the list of the machines in the connection. Each item brings the machine, the direction you have to look at in it and the other end, and `otra["direccion"]` is its address. `permiso` is already done: it returns whether it is allowed and the rule's id. Two things are returned together: `return SIN_RUTA, None` (no route), or `return LLEGA, regla` (it gets there).

1. Complete the gaps in order and check:

   ```sh
   python3 revisar.py programa
   ```

   If a failure holds you up for more than 15 minutes, write in plain words what has to be looked at and in which order, and go back to the code.
2. Run the twelve and compare with your table:

   ```sh
   python3 redes.py correr calafate
   python3 revisar.py predicciones
   ```

   If one doesn't match, **don't change your prediction**: write in `explanation` what you missed.
3. **Predict:** what is missing for `copias` to reach `192.0.2.200:443` (c-04)? Is a public address enough? Write it down and try it, without touching any file:

   ```sh
   python3 redes.py probar calafate copias 192.0.2.200 443 --publica copias=198.51.100.99
   ```

4. Break it on purpose: make `decide` choose the **largest** number. **Predict** which of the twelve change and run `python3 redes.py correr calafate`. Put it back as it was.
5. `sitio-nuevo` (new site) was given the site's identity. Compare c-06 and c-07: why does it get into the database while nobody gets into it on port 443? Who should be able to give that identity to a machine, and where is that written?

**To resume:** keep `trabajo/`. **You can stop here.**

## 4. Two rules that aren't right (20 min)

Nahuel says: “One day I couldn't get in to administer from the library. I put in a rule for a while, and it worked”. What was decided is this:

- Port 22 is entered **only** from the library, on any machine that can be reached from there. Nobody else, not even from another machine of the Red.
- The other connections stay as they are: what gets there, gets there, and what doesn't, doesn't.
- No rule is left that never decides.

1. Find the temporary rule that opens administration. Who does it let in today? Try at least two origins, one on the internet and one inside, with `python3 redes.py probar calafate ORIGIN DESTINATION 22`.
2. Find the rule that decides no connection, and the one that decides first. Explain why Nahuel couldn't get in.
3. **Predict** what happens if you only delete the temporary one. Then correct `trabajo/reglas.json` (rules) and check:

   ```sh
   python3 redes.py correr calafate --corregidas
   python3 revisar.py reglas
   ```

   There is more than one good correction. The checker looks at what gets there and what doesn't, not at how you wrote it.
4. Which of the twelve changed? Write down too what should be done with the administration connections that were already open.

**To resume:** keep `trabajo/`.

## 5. Six cases (20 min)

**No help.** Now the question is where it gets fixed. In `trabajo/casos.csv`, in `solved by`, put:

- **`network`**: it is enough to change an address, a route or a firewall rule of your own network.
- **`policy`**: it is enough to change who can ask the provider for what, or with which credential. Withdrawing a key or an account's access is this too, and so are a bucket's options.
- **`both`**: two things are outside what was decided, and fixing one leaves the other.

Each case is separate. Whatever isn't mentioned is already as it was decided.

1. A bucket with loan spreadsheets can be opened without an account from anywhere. Nobody outside should see them.
2. An access key of the program `copias` was left on the computer of someone who no longer works at the Red. With it, the buckets can be read from anywhere.
3. A test machine has a public address, and a rule lets anyone open a connection to its database. That database's accounts are fine. Nobody outside should be able to connect.
4. A program's machine can be entered on port 22 from anywhere, and it should be only from the library. Also, its identity can read every bucket, and it was decided that it reads one.
5. Someone who left the Red still gets into the provider's console with their account, from home.
6. The assistant's machine can open connections to the backups one, and it was decided that it can't. It uses no cloud credential to open them.

In `why`, one sentence: how whoever shouldn't get in gets in today. Then:

```sh
python3 revisar.py casos
```

If you change an answer, write in `explanation` what you had put. To finish: in case 1, someone proposes closing the ports of the five machines. What would you show them?

**To resume:** keep `trabajo/`.

## 6. The shipyard (15 min)

**No help.** Fictional case, and another network. A cooperative shipyard (`astillero`) uses another provider, and you don't know which. Read the first line before anything else:

```sh
python3 redes.py ver astillero
```

Predict the six in `trabajo/astillero.csv`, with the same columns and the same rules of the game. Only then:

```sh
python3 redes.py correr astillero
python3 revisar.py astillero
python3 revisar.py
```

The last one checks everything except your answers on paper and the free texts: you compare those with the solution. Write down which connection would give something else if this network had the other one's defaults, and why x-1 doesn't change.

**To resume:** keep everything before opening the solution.
