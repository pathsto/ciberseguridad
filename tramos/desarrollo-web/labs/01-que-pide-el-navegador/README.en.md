---
original: b643f332def4
---
# A page and its file server

Fictional case. A housing cooperative’s repairs page, for seeing what the browser asks for and what reaches the server. Everything happens on `127.0.0.1`: nothing leaves your machine.

You need Python 3.10 or later and a browser. There’s nothing else to install, and no special permissions or accounts are needed. The commands say `python3`; on Windows, type `python`.

## The files

| File | What it is |
| --- | --- |
| `sitio/` | The page, in Spanish: HTML, styles, script and images. Don’t work here, but in the copy that `preparar` leaves. |
| `laboratorio.py` | Builds your copy and checks your two tables. |
| `ejemplo/` | The library page that reading 1 shows. |

`preparar.sh` and `check.sh` do the same as `laboratorio.py preparar` and `laboratorio.py revisar`, for those who use Bash. `probar.sh` and `mantenimiento.py` are for whoever maintains the class and they solve the practice: don’t open them before you finish.

## Using it

From this folder, in a terminal:

```sh
python3 laboratorio.py preparar 29 en
python3 -m http.server 8021 --bind 127.0.0.1 --directory trabajo/sitio
```

Leave it open: every request shows up there. It closes with Ctrl-C. In the browser, go to `http://127.0.0.1:8021/`.

Complete `trabajo/pedidos.txt` and `trabajo/metodos.txt` with a text editor. Paste what the terminal showed into `trabajo/registro.txt`. In another terminal, in the same folder:

```sh
python3 laboratorio.py revisar pedidos
python3 laboratorio.py revisar metodos
```

29 always gives the same twelve actions. For others, rename `trabajo` and run `python3 laboratorio.py preparar en`. Without `en` at the end, the tables and the messages come out in Spanish.

## If something fails

- **`Address already in use`**, or on Windows a warning that the port is in use: another program holds 8021, or an earlier server is still open. Close it, or use another number in the command and in the address, for example 8022.
- **The browser says it can’t connect**: check that the server’s terminal is still open and that the address starts with `http://`, not with `https://`.
- **A list of files appears instead of the page**: the server is delivering another folder. Run the command from the lab’s folder, with `--directory trabajo/sitio`.
- **On the first visit requests are missing or there’s a 304**: the browser already had copies. Close every private window and open a new one.
- **You touched one of the site’s files and don’t know which**: rename `trabajo` and run `preparar` again.
- **“There is already a trabajo folder”**: it’s so as not to overwrite your tables. Rename it.

## Maintenance

`bash probar.sh` needs Linux or macOS. It starts the server, makes the requests without a browser and completes the tables, rightly and wrongly, to check that the checker accepts and rejects what it should. If it finds Chrome and Firefox, it repeats the practice with them, without a window and with a temporary profile; if not, it says so and carries on. `PUERTO=8022 bash probar.sh` changes the port.

Chrome’s list of requests comes from its debugging protocol, which has the data the Network panel shows; the panel isn’t opened. From Firefox only the server’s log is read. Which copies each browser uses may change with the version: the test requires what the practice needs, and it shows the rest.
