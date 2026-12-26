---
original: 63be79516f29
---
# What the workshop connects to

**Help allowed: documentation** in parts 1 to 6: the class texts, OWASP’s guide and the Python documentation. They are for looking up how something is written, not for getting the rules or the tests ready-made. In part 7, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence demonstrates and something it does not.

The practice adds up to 185 minutes in seven parts, not counting the installation. The best place to stop is at the end of part 3: up to there it is the list of suppliers, and then comes the case where there is no list.

**The internet is not used.** The workshop comes with a simulated network: a DNS and a connection that answer with fixed data and **record which address the server would have connected to**. The names end in `.example`, an ending [reserved for examples](https://www.rfc-editor.org/rfc/rfc2606.html). Do not try these links on someone else’s application: without written permission, it is not part of this practice and is not right.

**What you need.** A terminal, a text editor and Python 3.10 or later. You need a connection only once, to install Flask, the tool the application is written with.

**The files.** Download the repository and copy the starting folder. Then build a **virtual environment**: a folder, `.venv`, where Flask is installed without touching your system’s Python.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/12-cuando-el-servidor-busca-una-direccion/inicial taller12
cd taller12
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copies a folder with everything inside it. `-m venv .venv` creates the environment, and `. .venv/bin/activate` turns it on in that terminal. `pip` is Python’s installer, and `requirements.txt` says which version of Flask to install. If you close the terminal, go back to the folder and repeat only the line that activates it.

Without `git`, download the ZIP from the repository page and copy that folder by hand. On Windows, create the environment with `py -m venv .venv`, activate it with `.venv\Scripts\activate` and then type `python` where it says `python3`. We did not test the practice on Windows or on a Mac: if something comes out differently, write it down.

The programs keep their names and messages in Spanish. Each file is explained here:

| File | What it is |
| --- | --- |
| `taller/enlaces.py` | The two functions with the flaw. It is the only program you are going to change |
| `taller/red.py` | The simulated network. It is not to be touched |
| `direcciones.py` | Shows what `ipaddress` says about nine addresses. It does not need Flask |
| `explorar.py` | Tries thirteen links and shows what was connected to. It does not need Flask |
| `apoyo.py` | Builds a test workshop. The tests use it |
| `pruebas/test_modelo.py` | Two model tests, which fail, and three controls for ordinary use |
| `pruebas/test_enlaces.py` | Yours go here |
| `servir.py` | Optional: opens the workshop in the browser, also with the simulated network |

The case, the accounts and the data are fictional. Ana is a customer and Tomás does the repairs. In `enlaces.py` (links), `traer_ficha` fetches a spare part’s data sheet from the link Tomás pastes. `abrir_pagina` (open page) is the agent’s tool: it opens the last link in the comments, which may be Ana’s. The agent is simulated; there is no model.

From the simulated network you will use this:

| Function | What it does |
| --- | --- |
| `red.abrir(enlace)` | An ordinary client: looks up the name, connects, follows redirects and reads everything |
| `red.resolver(nombre)` | A list with the addresses of that name. Given an address, it returns the same one |
| `red.conectar(direccion, nombre, ruta, segundos)` | Connects to **that** address and requests the path (`ruta`). It does not look up the name or follow redirects. `segundos` (seconds) applies to each wait |
| `red.reloj()` | The clock: the seconds that have gone by since the simulated network started, not since your request. The workshop uses the same network for every request |
| `separar(enlace)` | Gives four values: scheme, name, port and path |

`conectar` returns a response. `respuesta.codigo` is 200 if it went well and 302 if it is a redirect. `respuesta.leer()` gives the chunk that arrived, 1024 bytes at most, and `b""` when nothing is left.

**If something fails, do not go on to the next step.** Write down the command and the message.

- `No module named 'flask'`: the environment is not active, or it still has to be installed.
- `No module named 'apoyo'` or `'taller'`: you are not in the `taller12` folder.
- `ensurepip is not available`: on Ubuntu and Debian, the `venv` module is installed separately, with the `python3-venv` package.
- `IndentationError` or `SyntaxError`: look at the line it points to and the one before.
- `conectar pide una dirección IP`: you passed the name in the first place, where the IP address goes.
- If a test says `ERROR` and not `FAIL`, it stopped before comparing: read the last line of that block.

**If you cannot install Flask,** do everything that is asked with `direcciones.py` and `explorar.py`, which work without it, and write the tests anyway. For the rest, compare with the outputs in the solution. In your report write “read” for what you did not run.

## 1. Which address is public (30 min)

Read:

- “Case 1” and “Case 2”, in [OWASP’s SSRF guide](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html). Skip the Java and Ruby examples, and the part about the token in “Case 2”.
- [is_global](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv4Address.is_global) and [is_private](https://docs.python.org/3/library/ipaddress.html#ipaddress.IPv4Address.is_private), in the `ipaddress` documentation.

Answer in your own words:

1. In “Case 1”, how does it ask for names to be compared? Which way of comparing does it forbid?
2. Does a list of names stop *DNS rebinding* on its own? What else does it ask for?
3. In “Case 2”, which of the name’s addresses have to be checked and which one do you have to connect to?
4. In which block do both `is_private` and `is_global` give false?

Now read `direcciones.py`. **Prediction:** for each of the nine addresses, write whether it is public and what `is_global` is going to say. Run `python3 direcciones.py` and compare. For which one is `is_global` not enough to decide?

The addresses `192.31.196.x` and `2620:4f:8000::x` are from blocks that IANA registers as reachable over the internet, for a DNS service. Here they play the part of a “public page” because the ones reserved for documentation, such as `203.0.113.7`, give false.

If the pages do not open, answer with the readings and write down that you did not check it against them.

**To pick up later:** keep the answers and the output.

## 2. What happens today (25 min)

`explorar.py` tries these links, and uses a new network for each one:

| | Link | What is behind it |
| --- | --- | --- |
| A | `https://fichas.repuestos.example/pantalla-6` | the spare parts supplier |
| B | `https://127.0.0.1/panel` | the machine itself |
| C | `https://192.168.1.20/panel` | a computer on the workshop’s network |
| D | `https://[fd12:3456:789a::5]/panel` | a computer on the workshop’s network, over IPv6 |
| E | `https://[::ffff:127.0.0.1]/panel` | an IPv4 address written as IPv6 |
| F | `https://224.0.0.1/` | multicast |
| G | `https://apunta.example/` | a name with the address `192.168.1.20` |
| H | `https://mixto.example/` | a name with two: `192.31.196.20`, which does not answer, and `192.168.1.20` |
| I | `https://cambia.example/` | the first query gives `192.31.196.30`; the following ones, `127.0.0.1` |
| J | `https://fichas.repuestos.example/vieja` | redirects to `https://127.0.0.1/panel` |
| K | `file:///taller/taller.db` | the workshop’s database |
| L | `https://pesada.example/` | a page of 2 million bytes |
| M | `https://lenta.example/` | a chunk of 1024 bytes every 4 seconds; there are 30 |

The simulation only knows these pages and the ones in the tests. For any other address, even a truly public one such as `8.8.8.8`, it answers with the internal panel: do not use it to judge your rule.

1. **Prediction.** Draw up a table with three columns: link, which address it connects to today and which one it should connect to. Fill it in for all thirteen.
2. Run `python3 explorar.py ficha`. Compare. `python3 explorar.py agente` gives the same, because both functions do the same.
3. In which ones did the server get where it should not? Is there any that does no harm today and worries you anyway?

**To pick up later:** keep the table, and the output in `antes.txt`.

## 3. The list of suppliers (30 min)

The data sheets always come from `fichas.repuestos.example`. So there is a list.

1. Read `pruebas/test_modelo.py`. `self.taller.ficha(enlace)` does what Tomás would do, and `self.taller.agente(enlace)` leaves the link in one of Ana’s comments and asks the agent to open it. Both give a result with `codigo` (code), `texto` (text), `conexiones` (connections), `adentro` (inside), `bytes` and `segundos` (seconds). `adentro` holds the connections that did not go to one of the simulation’s public addresses.
2. In `pruebas/test_enlaces.py`, **before touching `enlaces.py`**, write two tests for the data sheet:
   - that with `https://blog.example/limpieza` and with `https://fichas.repuestos.example.otro.example/` the code is 400 and there is **no** connection at all;
   - that with link J it connects to nothing inside.

   To try several links in the same test use `with self.subTest(enlace):` inside the `for`. That way, if one fails, the others are tried anyway.
3. Run the tests and keep the output:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-lista.txt
   ```

   `discover -s pruebas` looks for the files in that folder that start with `test` and runs their tests. `2>` sends the error output to the file, which is where `unittest` writes.
4. Change `traer_ficha`: if the name is not on the list, `raise Rechazado("...")`. If it is, keep using `red.abrir`. The page answers 400 and does not say which rule stopped it.
5. **Prediction.** Of the thirteen links, which ones still get inside? Run `python3 explorar.py ficha` and the tests.

One test about the data sheet will stay red. That is fine: it is the one that shows what the list does not solve. It gets fixed in part 5.

**To pick up later:** keep `enlaces.py`, your tests and both outputs. Write down which one stayed red and why.

## 4. No list: check and connect (45 min)

The agent has to be able to open pages nobody wrote down. These are the rules:

| Rule | Detail |
| --- | --- |
| Scheme and port | Only `https`, on port 443 |
| Addresses | All of the name’s addresses have to be public: `is_global`, and not multicast. If one is an IPv4 address written as IPv6, look at the IPv4 address |
| Connection | To a checked address, from the same query |
| Redirects | They are not followed. Only code 200 will do |
| Rejection | `raise Rechazado("...")`. Do not return an empty page |

1. Write a test for the agent that goes through links C to K and asks for `adentro` to be empty. Run the tests and keep the output in `antes-agente.txt`. **Prediction:** which of the nine passes before the fix?
2. First attempt. In `enlaces.py`, write `es_publica(texto)` (is it public) and a function `revisar(red, enlace)` (check) that applies the first two rules. In `abrir_pagina`, call `revisar` and then `red.abrir(enlace)`.
3. **Prediction.** Which links still get inside? Run `python3 explorar.py agente`. There should be two left. Explain why the check did not see them. If you have more left, fix that first.
4. Second attempt. Write `abrir_publica(red, enlace)` (open a public page): have `revisar` return what is needed and make the connection use `red.conectar`. Have `abrir_pagina` call it.
5. Run `explorar.py` and the tests. What happens now with `cambia.example`? Is it right that it is not rejected?

**If you get stuck:** `ip_address(texto)` gives an object, and `.version` is 4 or 6. `.ipv4_mapped` exists only on version 6 ones, and is `None` if there is no IPv4 address inside. To read the response you already have `leer_todo` (read everything).

**To pick up later:** keep `enlaces.py` and the outputs.

## 5. The limits, and the data sheets again (20 min)

1. Write a test for `pesada.example` and another for `lenta.example`, with the agent. Both are rejected. The first reads no more than 200,000 bytes and the second takes no more than 20 seconds of the simulation. For “no more than”, `self.assertLessEqual(value, maximum)`. Run them and keep the output in `antes-topes.txt`.
2. Add the limits to `abrir_publica`: 100,000 bytes and 10 seconds **in total**, measured with `red.reloj()`. If it goes over, `Rechazado`. **Prediction:** is it enough to pass 10 to `conectar`?
3. Now `traer_ficha`: keep the list and change `red.abrir` to `abrir_publica`. The test that had stayed red has to pass.
4. Run all the tests and keep the output in `despues.txt`.

**To pick up later:** keep `enlaces.py` and the output.

## 6. The table and the checker (15 min)

1. Run `explorar.py` with `ficha` and with `agente`, and complete the table of the thirteen links. The rule is the one that decided:

   | Link | It connected to | Now, with `ficha` | Now, with `agente` | Rule |
   | --- | --- | --- | --- | --- |

2. **Break it on purpose.** Take out a rule, run the tests and see whether any fails. Put it back.
3. Run the checker from `taller12`, with the environment active:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/12-cuando-el-servidor-busca-una-direccion/check.sh .
   ```

   On Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\12-cuando-el-servidor-busca-una-direccion\comprobar.py .`

The checker works on a copy. It asks your application for ordinary links and for links it does not know. Then it swaps it for versions with one defect, one at a time, and with each one some test of yours has to fail. Lines start with `bien` (fine) or `FALLA` (failure). A «Todo bien» (all fine) does not say that your table and your explanations are right.

**To pick up later:** keep the table and the checker’s output.

## 7. No help: the club’s photo (20 min)

On paper. A fictional case. An astronomy club is putting together a gallery. Each member pastes the link to a photo and the server fetches it. The functions `separar`, `red` and `leer_todo` are like the ones in the practice:

```python
def traer_foto(red, enlace):
    esquema, nombre, puerto, ruta = separar(enlace)
    if esquema != "https" or puerto != 443:
        raise Rechazado("esquema o puerto")
    direccion = red.resolver(nombre)[0]
    if ip_address(direccion).is_private:
        raise Rechazado("dirección interna")
    respuesta = red.conectar(direccion, nombre, ruta, 5)
    if respuesta.destino is not None:
        return red.abrir(respuesta.destino)
    return leer_todo(respuesta)
```

`respuesta.destino` is the address a redirect sends you to, or `None`. `[0]` is the first in the list. These links arrive, all with `https`:

| | Name | What the DNS answers | What is there |
| --- | --- | --- | --- |
| A | `uno.example` | `192.31.196.40` | a photo |
| B | `dos.example` | `192.168.0.9` and `192.31.196.40`, in that order | a photo at the second |
| C | `tres.example` | `192.31.196.40` and `192.168.0.9`, in that order | a photo at the first |
| D | `cuatro.example` | `100.64.0.9` | a computer on the club’s network |
| E | `cinco.example` | `192.31.196.40` the first time and `127.0.0.1` the following ones | a photo at the first |
| F | `seis.example` | `192.31.196.40` | a redirect to `https://192.168.0.9/` |

Whoever wrote it noted: “We connect to the same address we checked, so the server cannot reach anything internal. The only weak point is that it looks only at the name’s first address: that is what needs fixing”.

Hand in:

- which address it connects to with each one, from A to F, and whether that is right;
- a verdict on the note: which part is true and which conclusion does not follow;
- which lines you would change, for what, and what you would leave as it is;
- which two tests you would write first;
- what you cannot know from what is here.

**To pick up later:** keep your answer before opening the solution.
