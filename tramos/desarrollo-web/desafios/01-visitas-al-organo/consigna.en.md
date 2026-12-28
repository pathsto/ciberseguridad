---
original: 6faf0a020bdb
---

You get a page that looks fine and fails when it is used, the log of what the browser requested, and a repository with several changes mixed together. You find out why it fails, fix it and save each change separately.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Parts 1, 2 and 3 use classes 1, 2 and 4, to go deeper: you can skip them. Do part 4, the one about the changes, which is the one for objective 4. For that part it is enough to read the beginning of “The case” and “The repository”. It takes about 45 minutes.
-->

- **Allowed help: documentation.** Classes 1 to 4 and the documentation for what they use are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case. **The files and the log are prepared:** we wrote them for the case, with errors put in on purpose. The passwords, the names and the requests are made up.

A neighborhood offers visits to the tower where its pipe organ is. There is a page to announce them and a Git repository with the texts that get printed. The page and the texts are in Spanish; the words you need are translated below.

### What the page promises

- It makes sense without the style sheet. All of it can be used with the keyboard, and you can always see where the focus is. On a screen 320 pixels wide there is no need to scroll sideways.
- When it opens, the notice `cuantas` (“how many”) says how many visits are shown. Choosing a day leaves that day's visits in view and only those, and the notice says how many there are. “Todos” (all) shows them all.
- “Contar tu grupo” (count your group) is an aid for adding up people. It shows what was typed, exactly as it is, and the total. It sends nothing to the server and is lost on reload. That is fine: it is why those fields and the day one have no `name`.
- “Reservar” (book) sends name, cell phone and visit to `/reservas`.

`tubos.jpg` is 280 pixels wide. It shows the front of the organ: eleven metal pipes, with the tallest ones in the middle.

### `visitas.html`

`Jueves` is Thursday and `Sábado`, Saturday. `Quién viene` means “who is coming”; `Cuántas personas`, “how many people”; `Sumar`, “add”; `Vaciar la lista`, “empty the list”; `Celular`, “cell phone”. `completa` means fully booked and `libre`, that there is room.

```html
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width">
    <title>Visitas al órgano</title>
    <link rel="stylesheet" href="organo.css">
    <script defer src="visitas.js"></script>
  </head>
  <body>
    <main>
      <div class="titulo">Visitas al órgano de tubos</div>
      <img src="tubos.jpg" alt="foto1">
      <p><a href="historia.html">Historia del órgano</a></p>

      <h2>Próximas visitas</h2>
      <label for="dia">Qué día querés ver</label>
      <select id="dia">
        <option value="">Todos</option>
        <option value="jueves">Jueves</option>
        <option value="sabado">Sábado</option>
      </select>
      <p id="cuantas"></p>
      <table>
        <caption>Visitas de abril</caption>
        <thead>
          <tr><th scope="col">Día</th><th scope="col">Hora</th><th scope="col">Lugares</th></tr>
        </thead>
        <tbody id="visitas">
          <tr data-dia="jueves"><td>Jueves 1</td><td>18:00</td><td class="completa"></td></tr>
          <tr data-dia="sabado"><td>Sábado 3</td><td>10:00</td><td class="libre"></td></tr>
          <tr data-dia="jueves"><td>Jueves 8</td><td>18:00</td><td class="libre"></td></tr>
          <tr data-dia="sabado"><td>Sábado 10</td><td>10:00</td><td class="completa"></td></tr>
          <tr data-dia="jueves"><td>Jueves 15</td><td>18:00</td><td class="libre"></td></tr>
        </tbody>
      </table>

      <h2>Contar tu grupo</h2>
      <form id="grupo">
        <label for="quien">Quién viene</label>
        <input id="quien" type="text" required>
        <label for="personas">Cuántas personas</label>
        <input id="personas" type="number" min="1" required>
        <button type="submit">Sumar</button>
      </form>
      <ul id="lista"></ul>
      <p id="suma">Personas: 0</p>
      <div class="boton" id="vaciar">Vaciar la lista</div>

      <h2>Reservar</h2>
      <form method="get" action="/reservas">
        <label for="nombre">Nombre</label>
        <input id="nombre" name="nombre" type="text" required>
        <label for="nombre">Celular</label>
        <input id="celular" type="text">
        <label for="visita">Visita</label>
        <select id="visita" name="visita">
          <option value="sabado-3">Sábado 3</option>
          <option value="jueves-8">Jueves 8</option>
          <option value="jueves-15">Jueves 15</option>
        </select>
        <button type="submit">Reservar</button>
      </form>
    </main>
  </body>
</html>
```

### `organo.css`

```css
body { background-image: url("papel.png"); }
main { width: 640px; }
label { display: block; }
.titulo { font-size: 2rem; font-weight: bold; }
.boton { border: 1px solid #767676; padding: 0.5rem; }
.completa { background-color: #f3b7b2; }
.libre { background-color: #b7e0bf; }
:focus-visible { outline: none; }
```

### `visitas.js`

`filtrar` filters the rows; `sumadas` holds the people added so far.

```js
const dia = document.querySelector("#dia");
const visitas = document.querySelector("#visitas");
const cuantas = document.querySelector("#cuantas");

function filtrar() {
  let total = 0;
  for (const fila of visitas.rows) {
    if (dia.value !== "" && fila.dataset.dia !== dia.value) {
      fila.hidden = true;
    } else {
      total = total + 1;
    }
  }
  cuantas.textContent = "Visitas: " + total;
}

dia.addEventListener("change", filtrar());

const grupo = document.querySelector("#grupo");
const quien = document.querySelector("#quien");
const personas = document.querySelector("#personas");
const lista = document.querySelector("#lista");
const suma = document.querySelector("#suma");
const vaciar = document.querySelector("#vaciar");
let sumadas = 0;

grupo.addEventListener("submit", function () {
  const item = document.createElement("li");
  item.innerHTML = quien.value + ": " + personas.value;
  lista.append(item);
  sumadas = sumadas + personas.value;
  suma.textContent = "Personas: " + sumadas;
  grupo.reset();
});

vaciar.addEventListener("click", function () {
  lista.textContent = "";
  sumadas = 0;
  suma.textContent = "Personas: 0";
});
```

### The server log

It is complete. Only one browser used the site, and before 10:02 it had never opened it. The folder holds the files that answered 200 and `historia.html`.

```text
10:02:11 "GET /visitas.html" 200
10:02:11 "GET /organo.css" 200
10:02:11 "GET /visitas.js" 200
10:02:11 "GET /tubos.jpg" 200
10:02:12 "GET /papel.png" 404
10:02:12 "GET /favicon.ico" 404
10:05:40 "GET /visitas.html" 304
10:05:40 "GET /tubos.jpg" 304
10:05:41 "GET /papel.png" 404
10:05:52 "GET /reservas?nombre=Ivo&visita=jueves-8" 200
10:06:30 "GET /reservas?nombre=Ivo&visita=jueves-8" 200
```

At 10:05:40, Ivo opened the page again. At 10:05:52 Ivo sent the form, with a name and a cell phone filled in. At 10:06:30 Ivo reloaded what the server had answered. **Two identical bookings** were stored. The server's program stores a booking every time it receives a request at `/reservas`, with any method.

### The repository

Three people have a copy. The changes in the folder are not in any commit yet.

```text
$ git log --oneline
bfaa285 Precios nuevos
5cb6057 Pasar el jueves a las 18: a las 17 hay ensayo
c2e9adb Primera versión del folleto, el cartel y la guía
$ git status -s
 M cartel.txt
 M folleto.txt
 M guia.txt
?? pedidos.csv
```

From newest to oldest, the messages say “New prices”, “Move Thursday to 18: there is a rehearsal at 17” and “First version of the leaflet, the sign and the guide”. `cartel.txt` is the sign; `folleto.txt`, the leaflet; `guia.txt`, the notes for whoever leads the visit.

`M` is a tracked file that changed and `??`, one that Git does not track. What `git diff` shows, without the headers:

```text
cartel.txt
 HOY HAY VISITA AL ÓRGANO
 
-Punto de encuentro: puerta lateral
+Punto de encuentro: puerta de la torre

folleto.txt
@@ -1,7 +1,7 @@
 Visitas al órgano de tubos
 
 Jueves: 18:00
-Sábados: 11:00
+Sábados: 10:00
 
 La visita dura una hora.
 Se sube por una escalera angosta.
@@ -10,4 +10,4 @@ Menores de 12: gratis
 Hay baño en la planta baja.
 Se puede sacar fotos sin flash.
 
-Punto de encuentro: puerta lateral
+Punto de encuentro: puerta de la torre

guia.txt
 Nadie toca los tubos.
 El motor hace ruido: avisar antes.
 Al bajar, contar otra vez.
+Al final, apagar el motor.
```

The meeting point (`Punto de encuentro`) goes from the side door to the tower door. The line added to the guide says “At the end, switch off the motor”.

And what `git show bfaa285` shows, also without the headers:

```text
folleto.txt
 La visita dura una hora.
 Se sube por una escalera angosta.
-Entrada general: 800
+Entrada general: 950
 Menores de 12: gratis

guia.txt
 Abrir la torre diez minutos antes.
-Contar cuánta gente sube.
+Contar cuánta gente sube. No más de 15 a la vez.
 Nadie toca los tubos.
```

`Entrada general` is the general admission price. The line in the guide goes from “Count how many people go up” to “Count how many people go up. No more than 15 at a time”.

What is known:

- The Saturday visit moves to 10 because, starting this month, the tower closes at 11.
- The side door is under repair: that is why the meeting point changes.
- The motor was left on for a whole night. That is why the last line of the guide was added.
- `pedidos.csv` has names and cell phones of the people who book. It is used in that folder every day.
- `acceso.txt` has been tracked since `c2e9adb`. It holds the password for the visits' email account, `tubo-8812`, which is still in use. It is needed in the folder too.
- Today they ask for general admission to go back to 800, because fewer people came at 950. The limit of 15 people stays: the fire department asked for it.

## What you have to do

1. **The requests**<!-- con-niveles  (to go deeper)-->.
   - **a.** Read the three files, without looking at the log. Which files does the browser request the first time the page is opened, and which file names each one? Which file is named but not requested?
   - **b.** What is lost with each of the two 404s, and what keeps working?
   - **c.** At 10:05 there is no `organo.css`. Was the page shown without styles that time? Answer with a line from the log.
   - **d.** Explain why two bookings were stored. Write what changes in the form and what changes on the server so that opening that address again, from the history or through a link, stores nothing. With those two changes, is it impossible for one submission to be stored twice?
2. **The page**<!-- con-niveles  (to go deeper)-->. Apart from the method, there are **eight things** to fix between `visitas.html` and `organo.css`: six in the HTML and two in the style sheet. One of the six is repeated in several rows. For each one, write how the line ends up and which test by hand shows the problem.
3. **The program**<!-- con-niveles  (to go deeper)-->. `visitas.js` has **five errors**, and some hide others.
   - **a.** With the file as it is, someone chooses “Jueves”. Which rows are shown and what does the notice say?
   - **b.** Only one error is fixed, and now choosing “Jueves” hides rows. Then someone chooses “Sábado”. Which rows are shown and what does the notice say?
   - **c.** Only one error is fixed, a different one, and now the group's list stays in view after pressing “Sumar”. Someone adds `Coro <norte>` with 3 and then `Ana` with 2. What does the list read and what does the total say?
   - **d.** Write the five fixes: how the line ends up and which case shows it was needed. Then answer b and c with everything fixed.
4. **The changes.**
   - **a.** Split the changes in the three text files into commits. For each commit: which lines go in and the message, with the reason. For the first one that touches `folleto.txt`, also write the commands and what you expect to see in `git diff --staged` before saving.
   - **b.** Write what you do with `pedidos.csv` and with `acceso.txt` so that neither goes into new commits any more and both stay in the folder. What has to be done first about the password, and why is a commit not enough?
   - **c.** Take the admission price back to 800 without losing anything else. Write the steps, what `git diff --staged` has to show before saving, and the message. What would go wrong if you stopped at `git revert --no-edit bfaa285`?
   - **d.** Write the messages `git log --oneline` shows at the end, from newest to oldest, and what the price, the Saturdays and the line about counting people say then.

## What you hand in

A single text with the four parts<!-- con-niveles , or with part 4 if you do the essential version-->. There is no need to copy the whole files: the lines that change are enough. A typo does not matter if it is clear what the line does.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the requests, the eight lines of the page, the corrected program with its cases, and the commits with what each one shows.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A request:** look for the file that names it.
   - **A line of the program:** follow it with one case, row by row.
   - **A commit:** read which lines go out and which come in, and ask yourself whether they have a single reason.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, the fourth one counts.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all your parts in a single message.<!-- con-niveles  In the essential version, leave out what you skipped.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can make up an extra error, skip one, or say it tried the page without having opened it. Do not believe it without looking:

- Ask it for the specific case: what is chosen or typed, what is seen and which line decides it. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

### On your computer, if you like

This is optional. You can copy the three files into an empty folder, open `visitas.html` in the browser and try your fixes. You will see the page without the photo. You do not need it to complete the challenge.

## If you get stuck

- **You do not know why a file is missing from the log.** Look for another request that can only go out if that file was used. Go back to [reading 2 of class 1](../../clases/01-que-pide-el-navegador/lectura-2.en.md).
- **You cannot find the eight things on the page.** Go through each field and each button with `Tab`, and ask yourself what reaches the server. Go back to [reading 2](../../clases/02-html-y-css/lectura-2.en.md) and [reading 3 of class 2](../../clases/02-html-y-css/lectura-3.en.md).
- **You do not know what the program does.** Follow it with five rows on paper and note, for each one, whether `hidden` changed. Go back to [reading 2](../../clases/04-javascript-en-la-pagina/lectura-2.en.md) and [reading 3 of class 4](../../clases/04-javascript-en-la-pagina/lectura-3.en.md).
- **You do not know where to cut a commit.** Ask yourself what would go back together if you were asked to undo only that. Go back to [reading 2 of class 3](../../clases/03-un-cambio-por-vez/lectura-2.en.md).
- **The commit to undo carries two reasons.** Look at it before saving, with `--no-commit`. Go back to [reading 3 of class 3](../../clases/03-un-cambio-por-vez/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the files and the log are our own; the Git outputs come from a repository we set up for the challenge. What each method promises, from “[Safe, idempotent, and cacheable request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)”, on MDN. `git revert`, from [its manual](https://git-scm.com/docs/git-revert). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
