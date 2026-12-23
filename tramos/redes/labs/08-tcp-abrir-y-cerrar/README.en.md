---
original: 54d92ce968b4
---
# Opening and closing a TCP connection · local practice

For class 8 of Data Networks. It’s three separate things:

| File | What it is | Where it runs |
| --- | --- | --- |
| `tcp.py`, `casos/`, `redes/`, `preparar.sh` and `check.sh` | Parts 2 and 6: a connection’s numbers and which segment arrives | On any computer with Python 3.9 or later, with no network |
| `check.sh servidor` | Tests your server from part 5 | Python 3.10 or later; it uses `127.0.0.1` and a free port |
| `laboratorio.sh` | Optional: two hosts and a router, with network namespaces | Only in your Linux virtual machine, with `sudo` |

## Calculating

```sh
python3 tcp.py numeros casos/practica.txt
python3 tcp.py conectar redes/sin-vuelta.txt estudio fonoteca 20008
bash preparar.sh     # sets up a random round in trabajo/, without overwriting another
bash check.sh        # checks trabajo/respuestas.txt; exits with 0 if everything is right
```

`tcp.py` **calculates, it doesn’t observe**: it opens no connections and doesn’t look at your network. It assumes that no segment gets lost except for lack of a route, that each send is acknowledged separately and that there are no filters and no `rp_filter`. A network is written as in `redes/`: `equipo` (host) or `router`, and their lines `interfaz` (interface), `ruta <destination> via <router>` (route) and `escucha <port>` (listens). The row for each connected network comes from the interface.

## Testing your server

```sh
bash check.sh servidor ~/redes08/servidor_2.py
```

It opens your program with a port number, plays the client and says what’s missing. It takes less than a minute and closes whatever it opens. It expects the server to write a line once it’s listening, to answer `disponible` and then to close the connection, also with a client that asks for nothing, one that leaves and one that cuts off abruptly. It doesn’t matter how you close it. It doesn’t check that the descriptor is released.

## With network namespaces

**It hasn’t been run in a virtual machine yet.** It was written from the manual pages. If something fails, write down the command and the message.

```sh
sudo bash laboratorio.sh armar     # build; can be repeated: it deletes its own things and builds again
sudo bash laboratorio.sh ver       # view
sudo bash laboratorio.sh borrar    # delete
```

You need `iproute2`, `procps`, `tcpdump` and `curl`, the package names on Debian. The three hosts are the namespaces `rd8-estudio`, `rd8-r1` and `rd8-fonoteca`, and nothing connects to the machine’s network. If you already use any of those names, don’t run it: `armar` and `borrar` delete them.

## Maintenance

`bash probar.sh`, with an ordinary user, takes a little over a minute, because it waits for a `TIME-WAIT` to run out. It does the sums again another way, solves twenty rounds, runs on `127.0.0.1` the consoles and programs the class publishes, compares their outputs with the solution’s and checks that `check.sh` accepts three servers that comply and rejects eight that don’t. It needs Linux, `ss` and ports 20008 to 20011 free. Of `laboratorio.sh` it only looks, with a fake `ip`, at which namespaces it names. It holds the answers: don’t use it as a reference for the exercise.
