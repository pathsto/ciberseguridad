---
original: b4890242deb3
---
# The trout farm inventory

**Help allowed: documentation** in parts 1 to 4: the class texts and the manuals. They’re for understanding an option or a message, not for getting the answer. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference.

**What you need.** Paper, a text editor and, to check, Python 3.8 or newer. You don’t need a virtual machine or administrator permissions: the files are already saved. Only part 1 has a step to do on a Linux machine of your own, with the saved output for anyone who doesn’t have one.

It’s 150 minutes in five parts. You can stop at the end of any of them and go on another day.

**The network.** Fictional case. A trout farm has a shed with hosts that measure the oxygen in the ponds, store spreadsheets and weigh the batches. The office is on another subnet, on the other side of the router. The network, the people and the files are made up. The files are in Spanish; here is what each one is:

| File in `red/` | What it is |
| --- | --- |
| `plano.txt` | The plan: the shed’s hosts that someone wrote down, with name, address, MAC, owner and purpose |
| `tareas.txt` | The tasks: who uses what, according to the people who work there |
| `ss/*.txt` | What `sudo ss -ltunp` showed on each host you can log in to |
| `dhcp.leases` | The router’s address leases |
| `vecinos.txt` | The router’s neighbour table, on the shed side |
| `intentos.txt` | What each TCP port answered when tried from the office |

The hosts are `router`, `sondas` (collects the oxygen readings), `archivos` (stores the spreadsheets), `balanza` (the scale), `sensor-1` and `sensor-2`. The tasks, in English:

| Task | Who | How often | Host | What it uses |
| --- | --- | --- | --- | --- |
| T1 | the office computer | every day | `archivos` | the shared folders (smbd) |
| T2 | `sensor-1` and `sensor-2` | every minute | `sondas` | the program that receives the readings (mosquitto) |
| T3 | Hugo and Celia; at 7, the office assistant, an AI agent that writes the daily report | every day | `sondas` | the dashboard, http://192.168.60.10:8080 |
| T4 | the dashboard on `sondas` | every minute | `sondas` | the database (postgres) |
| T5 | Celia, when a batch is closed | once a month | `balanza` | the weighings, http://192.168.60.30:5000 |
| T6 | Irma | when updates are needed | `router`, `sondas`, `archivos`, `balanza` | administration over SSH (sshd) |
| T7 | every host in the shed | all day | `router` | addresses and names (dnsmasq) |

Irma, Hugo and Celia went over the list on 1 December 2026: it covers the last twelve months.

Download the material with `git clone https://github.com/pathsto/ciberseguridad.git`, if you don’t have it yet. From the `ciberseguridad` folder:

```sh
cd tramos/seguridad-redes/labs/01-inventario
bash preparar.sh
```

That creates `trabajo/`, where you’ll write. **Without Bash:** `python3 red.py armar`. **Without Python:** read the files in [the repository’s `red/` folder](https://github.com/pathsto/ciberseguridad/tree/main/tramos/seguridad-redes/labs/01-inventario/red), work on paper, skip part 4 and compare with the solution once you’ve saved your own.

## 1. What each option shows (25 min)

1. Open [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html). In “OPTIONS”, find the options `-l`, `-t`, `-u`, `-n` and `-p`. For each one, copy the manual’s short sentence and write in your own words what it asks for.
2. With that, answer:
   - What would you see if you forget the `-l`? Why is that listing no use for an inventory?
   - What changes in the address column if you forget the `-n`?
3. **Prediction.** You’re going to run `ss -ltunp` without `sudo`, with a program of yours listening. What will the last column show for your program? And for a system one, like `sshd`?
4. **On a Linux machine of your own**, like the virtual machine from Architecture, with two terminals:

   ```sh
   python3 -m http.server 8080 --bind 127.0.0.1   # terminal 1
   ss -ltunp                                      # terminal 2
   sudo ss -ltunp                                 # terminal 2
   ```

   Close the server with Ctrl+C. If it says `Address already in use`, use another number, like 8099. If `ss` isn’t found, you’re on a system that isn’t Linux: use listing A, at the end.
5. Choose three lines from the listing and write from where each one can be reached.

**To pick up later:** save the five definitions and what happened with the last column.

## 2. Who is on the network (25 min)

1. Read `red/plano.txt`. Look at the date.
2. **Prediction.** Without opening the other files: which hosts on the plan do you expect to find in the DHCP leases, and which not? Why?
3. Open `red/dhcp.leases` and `red/vecinos.txt`. Make a table with one row per **MAC**: which address it has on the plan, in the leases and among the neighbours. Where it doesn’t appear, put a dash.
4. Mark the rows where something doesn’t match. There’s a host that isn’t on the plan and another that is, with an out-of-date fact. Write which is which and what you based it on.
5. For the host missing from the plan, write in two columns what **is proven** and what **isn’t known**. Put its name in the one where it belongs.
6. In `trabajo/hallazgos.txt`, fill in the lines `equipo sin plano` (host not on the plan: its address, one file where it appears, the other one) and `cambió de dirección` (changed address: host, the address it has now).

**To pick up later:** save the table by MAC.

## 3. The inventory (50 min)

1. Open the four files in `red/ss/`. In `trabajo/inventario.txt`, write one line per **service**, with five fields separated by `|`: host, port, reach, tasks and owner. The first one is already there:

   ```text
   # equipo | puerto | alcance (local o red) | tareas (T1 T2, o nadie) | dueño
   router | tcp/22 | red | T6 | Irma
   ```

   - **One service, one line**, even if it listens at several addresses. DNS over UDP and over TCP are two: `udp/53` and `tcp/53`.
   - **Reach:** `local` if all its addresses belong to the machine itself; `red` (network) if any can be reached from another host.
   - **Tasks:** the numbers from `red/tareas.txt` that use it, or `nadie` (nobody).
   - **Owner:** the host’s, according to the plan.
2. **Prediction.** Without opening `red/intentos.txt`, note on paper, for each TCP service, what you expect it answered from the office: open, refused or no answer.
3. Open `red/intentos.txt` and compare. In one case, what `ss` says and what is seen from the office seem to contradict each other. Write two possible explanations and which test, made from which host, would separate them.
4. Which services in your inventory weren’t tried in those attempts? And which hosts? Look at where the addresses came from.
5. Fill in the line `servicio sin uso` (unused service) in `trabajo/hallazgos.txt`: the one that can be reached from the network and no task uses. It asks for host, port and the two files where you can see it working.
6. There’s another service nobody uses. Why doesn’t it go on that line?
7. Before running the checker, note which line you’re least sure about. Then:

   ```sh
   bash check.sh
   ```

   It says which line doesn’t match the files, without giving the answer. Its messages are in Spanish; `README.en.md`, in the same folder, explains them. **Without Bash:** `python3 red.py revisar clase`. If it says it couldn’t read a line, check that it has all five fields.
8. The sensors aren’t in `ss/`. Write what still has to be found out about them and who you’d ask.

**To pick up later:** save the two files in `trabajo/`.

## 4. A new network (25 min)

`preparar.sh` also built `trabajo/ronda/`, with another part of the farm: two hosts with `ss`, `incubadora` (incubator) and `deposito` (store), two thermometers and one host nobody wrote down. It’s drawn at random: yours is different from anyone else’s. In its tasks, `todos los días` is every day, `cada noche` every night, `una vez por mes` once a month, `todo el día` all day and `cuando hay que actualizar` when updates are needed.

1. Fill in `trabajo/ronda/inventario.txt` and `trabajo/ronda/hallazgos.txt`. This time, without looking at part 3.
2. Note which service made you hesitate most and which file settled it.
3. Run `bash check.sh ronda`, or `python3 red.py revisar ronda`. If something doesn’t match, first find **which file you misread** and then correct it.

The checker compares with the files. It doesn’t know whether the plan tells the truth or whether the task list is complete.

**To pick up later:** save the `trabajo/ronda/` folder.

## 5. What to do with each thing (25 min)

No help: no texts and no manuals.

1. **The service that isn’t needed at the trout farm.** Write a five-line plan: who you ask and what, what you note down first, which command you run, how you check it’s off and how you go back. The service has the same name as the program.
2. **The host not on the plan.** Write the first step you’d take today and which answer would make you disconnect it.
3. **A new case**, also fictional. An amateur radio club has a server, `bitacora` (logbook), and a host next to the mast, `antena`. Both are on the same subnet and belong to Noe. The office is on another one.

   Plan: `bitacora`, 192.168.90.10, MAC 02:00:00:90:00:10. `antena`, 192.168.90.20, MAC 02:00:00:90:00:20.

   `sudo ss -ltunp` on `bitacora`, without the queue columns:

   ```text
   Netid State  Local Address:Port Peer Address:Port Process
   tcp   LISTEN     127.0.0.1:6379      0.0.0.0:*    users:(("redis-server",pid=640,fd=6))
   tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=655,fd=6))
   tcp   LISTEN 192.168.90.10:873       0.0.0.0:*    users:(("rsync",pid=702,fd=5))
   tcp   LISTEN             *:3000            *:*    users:(("grafana",pid=731,fd=8))
   ```

   Tasks from the last twelve months, gone over by the whole club: `antena` sends its copy to `bitacora` over rsync once a month; the program on `bitacora` stores data in redis; Noe administers `bitacora` over SSH from the office.

   Attempts from the office: 22, `succeeded!`; 873, `succeeded!`; 3000, `timed out`; 6379, `Connection refused`.

   DHCP leases: only `antena`. The router’s neighbours on that subnet:

   ```text
   192.168.90.20 lladdr 02:00:00:90:00:20 REACHABLE
   192.168.90.66 lladdr 02:00:00:90:00:e1 REACHABLE
   192.168.90.10 lladdr 02:00:00:90:00:10 STALE
   ```

   Someone from the club wrote: “3000 is nothing to worry about, because it doesn’t answer from the office. The urgent thing is to turn off rsync: it’s old, it’s in plain sight and it’s used once a month. And there’s nobody extra in DHCP, so the hosts are the ones on the plan”.

   Hand in your assessment: what holds up and what doesn’t, what you’d do with each service and in what order, and which fact would change your mind.

**To pick up later:** save your assessment before opening the solution.

## Listing

**Listing A.** Real lines from `ss -ltunp` on Debian 13 (`ss` from iproute2 6.15.0), in a container set up to prepare this class. Several test services were running in the container; three lines are kept. A regular user, who had opened 8080:

```text
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*
tcp   LISTEN 0      4096       127.0.0.1:631       0.0.0.0:*
tcp   LISTEN 0      5            0.0.0.0:8080      0.0.0.0:*    users:(("python3",pid=72,fd=3))
```

The first two, seen by the administrator at the same moment:

```text
tcp   LISTEN 0      128          0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=12,fd=6))
tcp   LISTEN 0      4096       127.0.0.1:631       0.0.0.0:*    users:(("cupsd",pid=23,fd=6))
```

That 8080 was opened without `--bind`, which is why it says `0.0.0.0`. The title of the last column comes out stuck to the one before it: that’s how it is.

> **Source:** the options in part 1, from [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), link only. The output in listing A is our own. The files in `red/` were written for the class in the format that `ss`, `ip neigh` and `nc` gave on Debian 13, and the leases, in the format of the [`dnsmasq` code](https://thekelleys.org.uk/gitweb/?p=dnsmasq.git;a=blob;f=src/lease.c). The instructions and the cases are our own.
