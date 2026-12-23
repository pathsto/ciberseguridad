---
original: e237c02e267e
---
# The egress list for the agent’s host

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: the note “To pick up again” says what to save. If you do it in two sessions, the best place to stop is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class’s texts, the lab’s `README.en.md` and the RFC. It’s for looking up how something is written, not for being given the finished list. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have it, download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the terminal, go into the folder with `cd`, which changes folder. If the .zip ended up in Downloads and you unzipped it there, for example:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/05-salida-limitada
python3 salida.py
```

The second command runs the class’s program without asking it for anything, and shows how it’s used. On Windows, type `python` instead of `python3` in every command.

`salida.py` (way out) reads a list and requests written in files, and decides like the router and the proxy in reading 1. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network. Next to each result write “calculated by a program.” Its files and output are in Spanish; `README.en.md` translates them.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from [python.org](https://www.python.org/downloads/). If you can’t, do everything on paper: the solution has the real output to compare with.
- If it says it couldn’t read a file, check with `pwd` that you’re in the lab folder.
- If it names a line, that line is badly written. `README.en.md` shows the form.

## 1. What the proxy knows (20 min)

1. Open [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) and find §9.3.6, “CONNECT.” There, *origin server* is the destination server and *blind forwarding* is forwarding without interpreting.
2. Answer with the text in front of you:
   - Which two pieces of data does the request’s destination carry? What happens if the port is missing?
   - What does the proxy do with the data once the tunnel is open?
   - What example does it give of a dangerous port, and what could happen?
   - Which two ways of restricting `CONNECT` does it recommend?
3. Write two questions that such a proxy’s log can answer and two that it can’t.

If the page doesn’t open, do point 3 with reading 1 and note that it wasn’t checked against the source.

**To pick up again:** save your answers.

## 2. A week of logs (35 min)

Fictional case, the one for parts 2 to 5. A workshop restores old trams. On the `agente` host, an AI agent reads strangers’ messages and sends quotes. Today it can go out anywhere. The workshop logged for a week where it went.

1. Read `tareas.txt`, translated in `README.en.md`: it’s everything that host has to do.
2. Open `registros/semana.txt`. It has 49 made-up lines. This is how they’re read:

   | Line | What it says |
   | --- | --- |
   | `proxy CONNECT correo.tranvias.example:443 192.0.2.30 60229 546570` | It asked the proxy for that name and that port. The name had that address. 60,229 bytes went up and 546,570 came down |
   | `router UDP 203.0.113.9:53 - 69 200` | It sent something directly to that address, without going through the proxy |

3. **By hand**, make a table with one row per different destination and port: how many times it appears, on which days and which task explains it. If none does, write “none.”
4. Compare with the program, which groups the lines by destination:

   ```sh
   python3 salida.py resumir registros/semana.txt
   ```

5. Answer:
   - Which task doesn’t appear in the whole week? Does that mean it’s unnecessary?
   - Which of the varnish supplier’s hosts hadn’t been written down? Which two pieces of data make you say it’s that one?
   - Which lines show that having a proxy doesn’t force anyone to use it?
   - On Thursday at 03:12 there’s an upload unlike the others. Write what that line proves and two things it doesn’t.

**To pick up again:** save the table and the answers.

## 3. Writing the list (30 min)

1. Run `bash preparar.sh`. It sets up the folder `trabajo/` with your list to complete and ten random requests for part 5. If you don’t have Bash, for example on Windows, run `python salida.py preparar`.
2. Open `trabajo/lista.txt`. The first line is already done. Complete the others:

   ```text
   permite correo.tranvias.example 443     # tarea 1
   permite … …                             # tarea 2
   dns …                                   # qué servidor de DNS puede usar
   ```

   `permite` means allow, `tarea` means task, and the last comment says “which DNS server it can use.” Next to each line, which task needs it. If none needs it, it doesn’t go in.
3. For each destination in your table that you left out, write whom you’d ask and which answer would make you add it.
4. **Before checking**, choose one request that has to go through and one that has to fail, and follow them with your list.
5. Run `bash check.sh lista`, or `python salida.py comprobar lista`. It looks at two things: that everything the tasks need goes through and that no line opens anything more.

   Correct **one thing at a time**. If it says something is missing and you can’t find what, go back to `tareas.txt` and mark each task with the line that covers it. If after three tries it’s still the same, compare with the solution and write down what you failed to look at.

**What this result doesn’t show:** that a real proxy or router has that list loaded, or that `tareas.txt` is complete. Write in your own words what it does show.

**To pick up again:** save `trabajo/lista.txt`.

## 4. What if you filter by address? (20 min)

Someone proposes not using names: “let’s write down Monday’s addresses and that’s it.”

1. With `registros/semana.txt`, write down which address each name in your list had on Monday.
2. **By hand**, look in the rest of the week for two things: a name in your list that was no longer at that address, and an outside name that was at one of them. Write down day and time.
3. Compare. `por-ip` (by IP) takes your list, the log and the day the addresses are taken from:

   ```sh
   python3 salida.py por-ip trabajo/lista.txt registros/semana.txt 2026-11-02
   ```

   `SE CORTA` (gets cut off) is something in your list that would stop working. `SE CUELA` (slips through) is something outside it that would go through.
4. Write in three sentences why filtering by address fails here, with an example of each case.
5. Among what’s allowed there are two addresses the router can use without that problem. They’re at the end of `tareas.txt`. Which are they, and why do they work?

**To pick up again:** save the three sentences.

## 5. New requests, and what’s left (30 min)

1. Read `trabajo/pedidos.txt`. It has ten requests that aren’t in the week. There are two forms: `proxy CONNECT NAME:PORT`, through the proxy, and `directo TCP ADDRESS:PORT` (or `UDP`), directly, without going through it.
2. By hand, fill in `trabajo/respuestas.txt`: the number is already there; after the colon write `pasa` (it goes through), `router` (the router stops it) or `proxy` (the proxy stops it).
3. Write down how many you expect to have right and run:

   ```sh
   bash check.sh ronda
   ```

   Without Bash, `python salida.py comprobar ronda`. It says which rows to look at again, without giving the answer. To see the reason for each one, with your list:

   ```sh
   python3 salida.py aplicar trabajo/lista.txt trabajo/pedidos.txt
   ```

4. Among the requests, find one to a port that wasn’t planned and one to an outside DNS server. Who stops each one? What would happen with the second if the router only filtered what starts outside and let everything out?
5. **The answer that matters.** With your list in place, could the workshop’s data leave through an allowed destination? Write between six and ten sentences:
   - a concrete path, with the destination and which data would leave;
   - what the proxy would see and what it wouldn’t;
   - two limits that aren’t the list, and which part of the path each one cuts;
   - something that would still be possible even with those two.

   Check it yourself: did you name a destination in **your** list? Does each limit change what the host or the account can do, or does it only ask the agent to behave? Did you say which data leaves and what the proxy doesn’t see? Is what you listed as still possible still open with both limits in place?

**To pick up again:** save the round and your answer.

### Optional: a real proxy, on your virtual machine

It’s about 30 minutes more, which **aren’t** in the 165. **This part hasn’t been run yet:** the files and the commands were written from the manual of tinyproxy, a small proxy, and there’s no reference output. You need Debian 13, `sudo` to install, `curl` and Python. Everything listens on `127.0.0.1`, your own machine.

1. Install the program. `tinyproxy-bin` brings only the executable:

   ```sh
   sudo apt install tinyproxy-bin curl
   ```

2. Read `tinyproxy/proxy.conf`. `FilterDefaultDeny Yes` makes it reject whatever isn’t in `permitidos.txt` (allowed): without that line, the file would be a list of forbidden names. `ConnectPort` says which ports `CONNECT` accepts: with none, it accepts them all. `permitidos.txt` has one line, `^localhost$`: `^` and `$` mark the beginning and the end, so that a name that merely contains that word doesn’t count.
3. In one terminal, from the lab folder, start the proxy. `-d` keeps it in view and `-c` says which configuration to use:

   ```sh
   tinyproxy -d -c tinyproxy/proxy.conf
   ```

4. In another, a test server with an empty folder:

   ```sh
   python3 -m http.server 8806 --bind 127.0.0.1 --directory "$(mktemp -d)"
   ```

5. In a third, predict and try. `-x` says which proxy to use, `-p` forces it to ask for a tunnel with `CONNECT`, `--noproxy ''` keeps your settings from skipping it and `-m 5` cuts off after five seconds:

   ```sh
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://localhost:8806/
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://127.0.0.1:8806/
   curl --noproxy '' -m 5 -p -x http://127.0.0.1:8805 http://localhost:8807/
   curl --noproxy '' -m 5 http://127.0.0.1:8806/
   ```

   The second goes to the same server, asked for by address. The third, to a port that isn’t allowed. The fourth doesn’t use the proxy: what does it tell you about the router’s rule, which doesn’t exist here?
6. Look at what tinyproxy logged for each request and what it didn’t.
7. Stop both programs with Ctrl+C.

One difference from your list: in this configuration, ports and names are separate. If you allowed 443 and 8443, each port would hold for every name. And `ConnectPort` limits only `CONNECT` requests, not plain `http://` ones, which go without a tunnel.

## 6. The foundry’s night (30 min)

On paper and with **no help**. Don’t run anything until the end. Fictional case.

A bell foundry has an `agente` host like the workshop’s, with the same router and a proxy. These are all of the agent’s tasks: read the messages that arrive at `pedidos.campanas.example` and write down the orders there, consult a model at `api.modelo.example`, and save photos at `campanas.nube.example`. `nube.example` is a file service where anyone can open a space, and each space has its name: `SOMETHING.nube.example`. If the foundry’s DNS server doesn’t know a name, it asks outside for it. This is today’s list. The comments say “consult the model,” “read messages and write down orders” and “save photos at campanas.nube.example”:

```text
dns 192.168.50.3
permite api.modelo.example 443          # consultar el modelo
permite pedidos.campanas.example 443    # leer mensajes y anotar pedidos
permite *.nube.example 443              # guardar fotos en campanas.nube.example
```

And this is everything that went out, or tried to, between 02:00 and 03:00. The columns are time, who logged it, form, destination, address, bytes up and bytes down. If both byte counts are 0, the request was rejected:

```text
hora  quien  forma   destino                       direccion      subidos bajados
02:31 router UDP     203.0.113.9:53                -                    0       0
02:31 router UDP     203.0.113.9:53                -                    0       0
02:32 router UDP     203.0.113.9:53                -                    0       0
02:32 router UDP     203.0.113.9:53                -                    0       0
02:38 proxy  CONNECT pedidos.campanas.example:443  192.0.2.80        9120   31877
02:40 proxy  CONNECT k7.nube.example:443           203.0.113.80 310441862    1980
02:52 proxy  CONNECT campanas.nube.example:443     203.0.113.80     20418 1200344
```

This is the report going around:

1. “The 02:40 request went through the proxy, so it was to a place some task needs.”
2. “At 02:31 someone from outside was already controlling the host.”
3. “What was uploaded at 02:40 was the plans for the bells.”
4. “If, instead of names, `203.0.113.80` were allowed, the address of `campanas.nube.example`, the 02:40 request would have been stopped.”
5. “The rejections at 02:31 and 02:32 didn’t cut off every way out: at 02:38 the `agente` host reached `pedidos.campanas.example`.”
6. “With `campanas.nube.example` instead of the wildcard, data can no longer leave that host for a stranger.”

Hand in:

- a verdict on each point: **correct** if what’s written here shows it, **wrong** if it contradicts it, **unsupported** if it neither shows nor contradicts it;
- the first change you’d make to the list, with one request that has to keep going through and one that has to start failing;
- what you do with that host this morning, before knowing what happened;
- a limit that isn’t the list for one of the destinations that remain;
- what you can’t know from this and whom or what you’d ask.

Only then compare. Make a copy of `campanas/lista.txt` named `trabajo/campanas.txt`, change it and run:

```sh
python3 salida.py aplicar campanas/lista.txt campanas/pedidos.txt
python3 salida.py aplicar trabajo/campanas.txt campanas/pedidos.txt
python3 salida.py por-ip trabajo/campanas.txt campanas/noche.txt 2026-11-19
```

**To pick up again:** save your verdict before opening the solution.

> **Source:** part 1 reads §9.3.6 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), by R. Fielding, M. Nottingham and J. Reschke. The options in the optional part, from [tinyproxy.conf(5)](https://manpages.debian.org/trixie/tinyproxy/tinyproxy.conf.5.en.html). Both are only linked. The cases, the logs, the lists and the program are our own.
