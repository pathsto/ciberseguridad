---
original: 2f089212f9ad
---
# A test authority and five HTTPS servers

Fictional case. A rowing club’s servers, each with a different certificate, and a client that always verifies. It’s for predicting when it accepts and when it rejects. Everything happens on `127.0.0.1` and nothing leaves your machine.

You need Linux (the virtual machine from the Architecture stage will do), Python 3.10 or later, Bash, `openssl` 3 and `curl`. No special permissions or accounts are needed.

## The programs

| File | What it does |
| --- | --- |
| `autoridad.sh` | Creates two test authorities and five certificates in a new temporary folder. Read it before running it. |
| `emitir.sh` | Signs a certificate. `autoridad.sh` uses it, and so do you to fix the ones that are wrong. |
| `servidor.py` | Opens five HTTPS servers, on ports 8130 to 8134. It reads the certificates only once, when it opens. |
| `cliente.py` | Requests a page and says whether it accepted the server. It always verifies: it has no option to stop doing so. |
| `mirar.py` | Sits between the client and a server, on port 8129, and notes down what can be read without keys. |
| `preparar.sh` and `check.sh` | Build six cases to decide and review your answers. They calculate: they open no connections. |

`casos.py` is used by the last two. It has the rules written in code: open it after part 5. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don’t open them before you finish.

## The private keys

`autoridad.sh` creates private keys. They’re for testing, and even so they’re treated as if they weren’t: they stay in a temporary folder outside the repository, and only your user can read them. Don’t upload them anywhere or add these authorities to your system or your browser. When you finish, delete the folder, as part 4 says.

## Using it

From this folder:

```sh
bash autoridad.sh
```

The last line it shows starts with `export TLS13=`. Copy it into every terminal you use. Then, in one terminal:

```sh
python3 servidor.py
```

Leave it open: it shows whether a request reached each server. It closes with Ctrl-C, or on its own after 4 hours. In another one, follow the practice.

Part 5 needs neither the certificates nor the server:

```sh
bash preparar.sh
cat trabajo/casos.txt
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 13` always builds round 13. To start another one, rename `trabajo/`.

## If something fails

- **“Falta la variable TLS13”** (the TLS13 variable is missing): that terminal doesn’t have the `export TLS13=…` line. If you lost it, run `bash autoridad.sh` again: it builds a new folder, and you have to copy the new line into every terminal and reopen the server.
- **The client rejects all of them with `unable to get local issuer certificate`**: the server and the client are using different folders. Compare `echo "$TLS13"` in both terminals.
- **“No pude abrir … en el puerto”** (I couldn’t open … on port): another program is using that port, or an earlier server was left open. Look with `ss -ltn`, or use others with `python3 servidor.py --puerto 9130`, and add 1000 to the numbers in the practice. For `mirar.py`, `python3 mirar.py 9130 --puerto 9129`.
- **“No hubo conexión TCP”** (there was no TCP connection): the server, or `mirar.py`, isn’t open. `mirar.py` waits 5 minutes and closes. It isn’t a certificate failure.
- **The client says “Falló TLS, y no por el certificado”** (TLS failed, and not because of the certificate) through `mirar.py`: check that `servidor.py` is still open.
- **You renewed `vencido` and the client accepted without you restarting the server**: the server wasn’t open when you issued, and on opening it read the new certificate. To see the difference, issue the expired one again with `bash emitir.sh vencido reservas.remo.test club 20240101000000Z 20240331235959Z`, reopen the server and repeat the point.
- **`autoridad.sh` says “Hace falta OpenSSL 3”** (OpenSSL 3 is needed): check it with `openssl version`. The one that comes with macOS is LibreSSL and won’t do: use the virtual machine.
- **The client says `ACEPTADO con TLSv1.2` without you having added `--tls12`**: your Python is old. Check it with `python3 --version`: you need 3.10 or later.

## Maintenance

`bash probar.sh` does the practice from end to end: it creates the certificates, makes the requests, fixes all five, solves three rounds and compares ten with `openssl verify`. It uses a temporary folder and deletes everything on exit. `PUERTO=9130 bash probar.sh` changes the ports.

The healthy certificates are valid for 3650 days from when they’re created. The expired ones use fixed dates in 2024, so they always stay expired. The cases in `casos.py` carry their own date and don’t look at the clock.
