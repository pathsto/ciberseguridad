---
original: 78a90298f643
---
# Your own HTTP server

Fictional case. A practice server with the prices of Marta’s hardware store, for writing HTTP requests by hand and seeing what it answers. Everything happens on `127.0.0.1`: nothing leaves your machine, except one lookup of a name ending in `.test`, reserved for testing.

You need Linux (the virtual machine from the Architecture stage will do), Python 3.10 or later, Bash and `curl`. No special permissions or accounts are needed. On macOS almost everything works, but the silent port may behave differently: use the virtual machine for that part.

## The programs

| File | What it does |
| --- | --- |
| `servidor.py` | Opens the hardware store on port 8012, an intermediary on 8013 and a port that doesn’t answer on 8014. 8015 is left free on purpose. |
| `enviar.py` | Sends a file as it is over a connection and shows what arrives, with the line endings visible. It doesn’t know HTTP. |
| `preparar.sh` | Builds a connection with several responses in `trabajo/`. |
| `check.sh` | Compares your answers with that connection and says what to review. |

`ronda.py` and `comun.py` are used by the others. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don’t open them before you finish.

## Using it

From this folder, in a terminal:

```sh
python3 servidor.py
```

Leave it open: every connection and every request shows up there. It closes with Ctrl-C, or on its own after 90 minutes. In another terminal, in the same folder, follow the practice.

Part 3 doesn’t need the server:

```sh
bash preparar.sh
cat trabajo/conexion.txt
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 12` always builds round 12. To start another round, rename `trabajo/`.

## If something fails

- **“No puedo usar los puertos”** (I can’t use the ports): another program holds one of them, or an earlier server is still open. Look with `ss -ltn` or use others with `python3 servidor.py --puerto 9012`, and add the same amount to the numbers in the practice.
- **`enviar.py` says there was no connection**: check that `servidor.py` is still open in the other terminal.
- **A 408 you didn’t expect**: the request is missing the empty line at the end. Look at what you sent in the output of `enviar.py`: every line has to end in `\r\n`.

## Maintenance

`bash probar.sh` starts the server, makes every request in the practice, solves three rounds and closes everything. It uses a temporary folder. `PUERTO=9012 bash probar.sh` changes the ports.

The server doesn’t send the `Date` header, so that the output can be compared. A server with a clock has to send it in 2xx, 3xx and 4xx responses. It rejects any request with a body.
