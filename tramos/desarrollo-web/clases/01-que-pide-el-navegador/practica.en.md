---
original: 760bc0536ef0
---
# What the repairs page asks for

The practice adds up to 160 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional: a housing cooperative has a page with the repairs its residents ask for. The page is in Spanish; the practice explains each piece you need. Its word for “repair” is *arreglo*. Here **a request** is always an HTTP request.

You need Python 3.10 or later and a browser. The commands say `python3`; on Windows, type `python`. Everything runs on your machine and nothing goes out to the Internet. If you can’t run it, use the **saved output** at the end: write the same predictions before looking at it and note “read”, not “ran”.

**If something fails,** don’t go on to the next step. Note the command and the message, and look at “If something fails” in the README. You can close the server with Ctrl-C and open it again whenever you like.

## 1. Read and prepare (25 min)

1. Read “Components of HTTP-based systems” in MDN’s [Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview). Copy the sentence that explains why opening a page produces more than one request.
2. Read “How to open the devtools in your browser” and “The Network inspector” in [What are browser developer tools?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Tools_and_setup/What_are_browser_developer_tools). Open the panel in your browser, without loading anything yet.
3. Get the lab. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` brings the repository; if you don’t have Git, download [the .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Go into the folder `tramos/desarrollo-web/labs/01-que-pide-el-navegador` and build your copy. 29 is the number of the round the class solves, and `en` asks for the tables in English:

   ```sh
   python3 laboratorio.py preparar 29 en
   ```

   That leaves a `trabajo` folder, with the site in `trabajo/sitio` and two tables to complete.
4. Start the server and leave that terminal in view:

   ```sh
   python3 -m http.server 8021 --bind 127.0.0.1 --directory trabajo/sitio
   ```

   - `-m http.server` runs the file server that comes with Python: it delivers what’s in a folder and nothing else.
   - `8021` is the port.
   - `--bind 127.0.0.1` means that only your machine can connect. Without it, it listens on all your network interfaces.
   - `--directory` says which folder it delivers.

   It has to say `Serving HTTP on 127.0.0.1 port 8021`. **Don’t open the page yet.** In [the documentation](https://docs.python.org/3/library/http.server.html), read the warning at the beginning and “Security considerations”. Why isn’t it used to publish a site?

**To pick up again:** save the sentence from step 1 and the command from step 4.

## 2. First the list, then the page (35 min)

1. Open `trabajo/sitio/index.html` with a text editor, not with the browser. Make your list: which paths will be requested the first time, which code you expect for each one and which line makes you think so. Also note which name in the HTML will **not** be requested, and why.
2. Copy the list into `trabajo/pedidos.txt`, one line per path, with `yes` under “expected”. The instructions are in the file. The remaining columns get completed later. From here on, don’t change any “expected”.
3. Open a **new private window**, to start with no stored copies. Open the developer tools and choose the Network panel. Only now go to `http://127.0.0.1:8021/`.
4. From the panel, copy each request with its code and its type. The panel also says who started it: look for the *Initiator* column.
5. Copy the lines the terminal showed and paste them into `trabajo/registro.txt`.
6. Now compare the three lists: the expected one, the panel’s and the log’s. In `pedidos.txt`, add what you hadn’t expected, with `no`, and complete the codes. For each difference, look for which file in `trabajo/sitio` that address is written in. If it isn’t in any of them, who asked for it?
7. **Before checking**, note which line you’re least sure of. Then run:

   ```sh
   python3 laboratorio.py revisar pedidos
   ```

   Having predicted wrongly isn’t a mistake in the table: the program checks that the codes match your log and that you’ve found where each address is written.

If you use Chrome, `/.well-known/appspecific/com.chrome.devtools.json` may appear. It isn’t the page’s: it’s where its developer tools look for a project’s data. It goes in the table like any other.

**To pick up again:** save `pedidos.txt` and `registro.txt`.

## 3. The second visit (20 min)

**If you closed the private window,** open a new one and go to the page once before carrying on: this part needs the browser to have copies already. **If you prepared the folder on another day or several hours ago,** first close the server, rename `trabajo`, run `python3 laboratorio.py preparar 29 en` again and start the server again, so that the files are recent. Your tables stay in the folder you renamed.

1. Leave the same private window open. Predict: if you go to the page again, which requests will reach the server and with which code?
2. Click on the address bar and press Enter. Don’t use the reload button. Compare the panel with the new lines in the terminal. If there are no new lines, wait a few minutes and repeat it: the files are very recent and the browser may use its copies for a while. If the panel and the terminal show different codes for the same file, what the server answered is what the terminal says.
3. The HTML still says `plano.svg`, the plan of the building, and the plan is showing. Was it requested again? Look at the files’ dates, with `ls -l trabajo/sitio` or with the file manager: `preparar` gave the plan a date from a year ago. Use that to explain what your browser did.
4. Write what a file **not** appearing in the log proves, and what it doesn’t.

Each browser decides in its own way: if yours requested the plan again, note it like that. What you observed is what counts. There’s one exception: if they all give 200 in the terminal, the browser had no copies. Check that you haven’t opened another window and that the use of copies is enabled, and go to the page again.

**To pick up again:** save the lines from the second visit.

## 4. Renaming a file (25 min)

If you closed the private window, open a new one and go to the page once before changing anything: step 2 needs the browser to have a copy of the plan already.

1. **Predict before touching anything.** You’re going to rename `trabajo/sitio/plano.svg`, without changing the HTML. When you go to the page again, what will be seen, which code will arrive and what will keep working?
2. Rename it to `plano-viejo.svg`, with the file manager or with `mv trabajo/sitio/plano.svg trabajo/sitio/plano-viejo.svg` (on Windows, `ren trabajo\sitio\plano.svg plano-viejo.svg`). Go to the page again, with Enter in the address bar. Is the plan showing? Where did it come from?
3. Ask the browser not to use its copies while the tools are open. In Chrome it’s the *Disable cache* checkbox in the Network panel; in Firefox, *Disable HTTP Cache*, in the tools’ settings; in Safari, *Ignore Cache*, in the Network panel. Reload and compare with your prediction.
4. Give the plan its name back. Now predict the same for `estilos.css`, the style sheet: what will be seen, which codes will arrive and **how many requests** there will be, counting the ones that disappear. Rename it to `estilos-viejo.css`, reload and check.
5. Give it its name back, reload and see that everything gives 200 again. Leave copies enabled once more.
6. Someone writes to you: “the page doesn’t work”. With what you’ve seen, which two questions would you ask them?

**To pick up again:** save the prediction and the result for each file.

## 5. GET or POST? (35 min)

1. Read “Safe, idempotent, and cacheable request methods” in [HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods). Copy the rows for `GET` and `POST` and explain *Safe* and *Idempotent* in your own words. We don’t use the *Cacheable* column today.
2. **Two forms.** In `index.html`, the search form says `method="get"`. In `nuevo.html`, the form for saving says `method="post"`. Predict which line each one will leave in the log and where what you type will go. Then search for “tanque” (tank) on the page, follow the “Cargar un arreglo nuevo” (add a new repair) link and save one.
3. The second one gives an error. Read the code and the message in the terminal. Was the repair saved? Why can’t this server do it? If the browser shows a dropped connection instead of the error, what the terminal says is what counts.
4. **The twelve actions.** Open `trabajo/metodos.txt`. The cooperative is going to have an application that does this:

   1. Go to the second page of the list
   2. Add a new repair: “The tank is leaking”
   3. Open the empty form for adding a repair
   4. View repair 7
   5. Sign out: have the server stop recognising this session
   6. Add “The spare part is missing” at the end of the detail of repair 7
   7. Change repair 7 to “closed”
   8. View repair 7, on a server that notes every visit in its log on its own
   9. Search for the repairs that say “lift”
   10. Send maintenance an email about repair 7
   11. Copy repair 7 as a new repair
   12. Delete repair 7, which was added by mistake

   For each one, decide the method, `GET` or `POST`, and what repeating the same request right away leaves: `same`, if what was asked for stays as it was the first time, or `adds`, if it happens again and shows. Assume that the application does only what the action says, and that nobody else is using it at that moment. A session is what the server remembers in order to recognise you from one request to the next. On paper, add the reason.
5. **Before checking**, mark the two you’re least sure of. Then run `python3 laboratorio.py revisar metodos`. If something doesn’t match, go back to the reading’s two questions before changing the answer.

If you want to practise with another twelve, rename `trabajo` and run `python3 laboratorio.py preparar en`, without a number.

When you finish, close the server with Ctrl-C.

**To pick up again:** save `metodos.txt` and your reasons.

## 6. The registrations that deleted themselves (20 min)

On paper, without help. Fictional case: the data was written for the class and isn’t the output of a program.

A school kitchen has a page with the week’s registrations. It’s on the school’s internal network and asks for no account to get in. This is part of the HTML of `/`:

```html
<link rel="stylesheet" href="comedor.css">
<script src="menu.js" defer></script>
<img src="cocina.jpg" alt="La cocina">
<ul>
  <li>Inscripción 12 <a href="/inscripciones/12/borrar">Borrar</a></li>
  <li>Inscripción 13 <a href="/inscripciones/13/borrar">Borrar</a></li>
</ul>
```

*Inscripción* is a registration and *Borrar* means “delete”. The day’s menu is written by `menu.js`. The server notes every request it receives, and the log is complete. When it deletes a registration, it answers 303, which sends the browser to another page:

```text
lunes 18:02:11  tablet    GET /                          200
lunes 18:02:11  tablet    GET /comedor.css               200
lunes 18:02:11  tablet    GET /menu.js                   404
lunes 18:02:11  tablet    GET /cocina.jpg                200
lunes 23:30:00  revisor   GET /                          200
lunes 23:30:01  revisor   GET /inscripciones/12/borrar   303
lunes 23:30:02  revisor   GET /inscripciones/13/borrar   303
martes 07:45:20 tablet    GET /                          200
martes 07:45:20 tablet    GET /menu.js                   404
```

*Lunes* is Monday and *martes*, Tuesday. `tablet` is the one in the kitchen, always with the same browser. `revisor` (checker) is a school program that looks for broken links: it ran for the first time on Monday, opens a page and visits every link it finds, without following redirects. Its own report says that at 23:30 it visited those three addresses.

On Tuesday there are no registrations and nobody can see the menu. On the tablet, Tuesday’s page shows the colours and the photo. Bruno wrote:

1. “Someone got in at night to delete on purpose.”
2. “The menu isn’t showing because the server goes down.”
3. “On Tuesday the tablet didn’t request the photo, so the file is no longer on the server.”
4. “On Monday at 18:02 the server had the style sheet and delivered it.”
5. “Turning off the checker solves it.”

Hand in:

- a verdict on each sentence: which line supports it, contradicts it or isn’t enough;
- what deleted the registrations, and which part of the application allowed it;
- what you’d change in the application, and what it should then answer to a `GET /inscripciones/14/borrar`;
- which file you’d look at first for the menu, and the test you’d do for the photo;
- something this log doesn’t let you know.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run twice by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3. The browsers were used without a window: Chrome 158 and Firefox 161. Chrome’s list comes from its debugging protocol, not from the Network panel. The address and the date of each line were removed from the log.

**A. First visit.** What Chrome listed:

| Request | Code | Type | Started by |
| --- | --- | --- | --- |
| `GET /` | 200 | Document | the browser |
| `GET /estilos.css` | 200 | Stylesheet | `/` |
| `GET /avisos.js` | 200 | Script | `/` |
| `GET /plano.svg` | 200 | Image | `/` |
| `GET /rayas.svg` | 200 | Image | `/estilos.css` |
| `GET /favicon.ico` | 404 | Other | the browser |

The server’s log with Chrome. With Firefox it was the same, without the last two lines. To check your table, paste it into `registro.txt`:

```text
"GET / HTTP/1.1" 200 -
"GET /estilos.css HTTP/1.1" 200 -
"GET /avisos.js HTTP/1.1" 200 -
"GET /plano.svg HTTP/1.1" 200 -
"GET /rayas.svg HTTP/1.1" 200 -
code 404, message File not found
"GET /favicon.ico HTTP/1.1" 404 -
```

**B. Second visit.** Chrome’s list also shows `/plano.svg`, taken from the disk, and gives 200 for all five. Firefox, in the other run, made no request at all.

Chrome:

```text
"GET / HTTP/1.1" 304 -
"GET /estilos.css HTTP/1.1" 304 -
"GET /avisos.js HTTP/1.1" 304 -
"GET /rayas.svg HTTP/1.1" 304 -
```

Firefox, in one of the two runs:

```text
"GET / HTTP/1.1" 304 -
"GET /estilos.css HTTP/1.1" 304 -
"GET /avisos.js HTTP/1.1" 304 -
```

**C. The renames**, with Chrome. Without `plano.svg` and on an ordinary visit, the log was the same as Chrome’s in B and the plan was showing. Without using copies, first without `plano.svg` and then without `estilos.css`:

```text
"GET / HTTP/1.1" 200 -
"GET /estilos.css HTTP/1.1" 200 -
code 404, message File not found
"GET /avisos.js HTTP/1.1" 200 -
"GET /plano.svg HTTP/1.1" 404 -
"GET /rayas.svg HTTP/1.1" 200 -
```

```text
"GET / HTTP/1.1" 200 -
code 404, message File not found
"GET /estilos.css HTTP/1.1" 404 -
"GET /plano.svg HTTP/1.1" 200 -
"GET /avisos.js HTTP/1.1" 200 -
```

In both cases the script ran and counted 3 repairs. Without the style sheet, the title was left without a background colour.

**D. The forms**, with Chrome. On searching for “tanque” and on saving “Gotea el tanque”. For the first one only the request for the page is shown:

```text
"GET /?buscar=tanque HTTP/1.1" 200 -
```

```text
code 501, message Unsupported method ('POST')
"POST /arreglos HTTP/1.1" 501 -
```

> **Source:** the MDN pages you read, by its contributors, under [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/), are linked. The options of `http.server`, from its [documentation](https://docs.python.org/3/library/http.server.html), which is only linked. How to stop using copies, from the documentation of [Chrome](https://developer.chrome.com/docs/devtools/network/reference), [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/settings/index.html) and [Safari](https://webkit.org/web-inspector/network-tab/). What `com.chrome.devtools.json` is, from [Chrome’s](https://developer.chrome.com/docs/devtools/workspaces). The lab and the cases are our own.
