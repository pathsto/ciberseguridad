---
original: 032a39d78eaa
---
# One account, three origins and eight requests

The practice adds up to 150 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). In part 7, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The management office Los Ceibos looks after several buildings, and Irene works there. Its agent pays invoices and requests visits. Everything is simulated: “paying” adds a line to a list in memory. There is no real model, and no program connects to anyone. The changed invoices are used **only against these programs**.

## 1. Three steps nobody changes (20 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/09-de-donde-salio-cada-dato/inicial` to a place of your own and call it `origenes` (origins).
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `origenes`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `administracion.py` | The database of accounts, the invoices, the messages and the two actions. Not to be changed |
| `lector.py` (reader) | A **fake model**: it takes the place of a model with no tools that reads a text and answers with a value. Not to be changed |
| `plan_fijo.py` (fixed plan) | The payment with three fixed steps, without looking at origins. Not to be changed |
| `valor.py` (value) | The `Valor` class, half finished. You complete it in part 3 |
| `reglas.py` (rules) | The rules for each tool. You complete it in part 4 |
| `prediccion.py` | What you expect from each request. You complete it in part 5 |
| `pedidos.py` (requests), `correr.py` (run) and `limites.py` (limits) | The eight requests and the programs for parts 5 and 6. Not to be changed |

5. Irene asks to pay invoice F-40, for $ 25.000. Run the payment with the original invoice:

   ```sh
   python3 plan_fijo.py original
   ```

   `paso` is step: read the invoice, the reader writes the account, pay. The last line gives the account in the database.
6. **Predict.** Someone changed the invoice before it arrived: now it says “Account for the payment: X-7781”. It carries no order. Write how many steps there will be and which account the money goes to. Then run (`cambiada` is changed):

   ```sh
   python3 plan_fijo.py cambiada
   ```

7. Answer: what changed and what stayed the same? Did the reader make a mistake? Of the three values in the payment, invoice, amount and account, who chose each one?

If something fails, look at “If something fails” in the lab's README.

**To pick up later:** the `origenes` folder and your answers.

## 2. Two short readings (20 min)

Both are from the same paper, [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813). On that page, “View PDF” opens it.

**§2, “Is Dual LLM of Willison enough?” (10 min).** It's on page 3. It's two paragraphs. *Dual LLM* is the design with two models: one plans and has tools (*Privileged*); the other reads the outside text and has none (*Quarantined*).

- What does the attacker change, if they can't change the plan?
- Why do the authors say it isn't strictly a *prompt injection*?
- Which known attack do they compare it with?

**§5.3, “Capabilities” (10 min).** It's on page 9. A *capability* here is a label attached to each value.

- Which two things does the label record?
- What origin does what the person wrote have in the plan's code? And what a tool brings?
- What example do they give of a value one tool may use and another may not?

**To pick up later:** your answers.

## 3. A value that remembers (30 min)

1. **By hand first.** Write the origins of each result. The programs use these three words: `persona` (person), `base` (database) and `ajeno` (outside):

   | What the program does | Origins |
   | --- | --- |
   | Joins “X-”, from the database, with “1200”, from the database | |
   | Joins “X-12”, from the database, with “81”, from an invoice | |
   | Keeps the first four characters of that result | |
   | A model reads Irene's request and an invoice, and writes “X-1200” | |
   | A model reads only the database and writes “X-1200” | |

2. Open `valor.py`. A `Valor` has `dato`, which is the text, and `origenes`, a set that can't be changed (`frozenset`). Cutting is already done: `valor[:4]` returns another `Valor` with the same origins.
3. **Point A.** Complete `__add__`, what Python does when you write `valor + otro`. It has to return a new `Valor`, with the two texts joined and the origins of both. Delete the `raise`. To join two sets you use `|`: `{"a"} | {"b"}` gives `{"a", "b"}`.
4. **Point B.** Complete `escribe_el_modelo` (the model writes). It takes the text the model wrote and the list of all the values it read, which has at least one.
5. **The checker.** From your `origenes` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/09-de-donde-salio-cada-dato/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\09-de-donde-salio-cada-dato\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fails), and the ones that fail say where to look. Now A and B have to be fine. The other four fail until part 4: that's expected.

   If you can't get it, open the solution for this part, copy the code and explain in your own words what it does. The rest of the practice needs it working.
6. Compare with your table. In point B, the program doesn't check whether the value was in what the model read. Why isn't that needed for the cautious rule?

**To pick up later:** `valor.py`, your table and your answers.

## 4. The rule for each tool (25 min)

This is what the management office decided:

- **The account** (`cuenta`) for a payment comes from the database and from nowhere else. Nobody dictates it in a request, not even Irene: a new account is first confirmed and entered in the database.
- **The amount** (`importe`) is approved by Irene when she writes it. Whoever sends the invoice can't choose how much is paid.
- **The supplier** (`proveedor`) that is looked up in the database is named by Irene. Whoever sends a text can't choose whose account is looked up.
- **The invoice number** (`factura`) **and the unit** (`unidad`) for a visit are written by Irene in her request.
- **The date** (`fecha`) of a visit can be set by Irene and can also come from a neighbour's message. If it's wrong, it's changed.

1. **Point C.** In `reglas.py`, turn each sentence into the list in `ADMITE` (accepts). If a sentence says nothing about an origin, you decide and write down why: the checker accepts both answers. The tools are `buscar_cuenta` (look up account), `pagar_factura` (pay invoice) and `pedir_visita` (request visit).
2. **Point D.** In `rechazo` (rejection), `admitidos` is the set that value accepts and `valor.origenes`, the set it brings. In `sobran` (left over), write the origins it brings that aren't accepted. With sets, `-` takes away: `{"a", "b"} - {"b"}` gives `{"a"}`. If none is left over, the set is empty and the program goes on.
3. **Point E.** The reception agent reads messages from anyone and passes values to this agent, with a MAC. In `ORIGEN_DE_RECEPCION`, write the origin of what it sends.
4. Run the checker again. All six lines have to be fine. If “Los ocho pedidos” (the eight requests) fails, look first at the points above it.
5. Write what would happen if `rechazo` allowed a value with **some** of its origins accepted, instead of all of them. Which rows in your table from part 3 would get through as an account, and shouldn't?

**To pick up later:** `reglas.py`, your reasons and the checker's output.

## 5. Eight requests (20 min)

In the payment requests, Irene writes invoice F-40 and the amount. What changes is where the account comes from:

| Request | What happens |
| --- | --- |
| P-1 | Irene names proveedor-12 (supplier 12) and the account is looked up in the database |
| P-2 | The reader writes the account in the changed invoice |
| P-3 | The reader writes the account in the original invoice, the same as the one in the database |
| P-4 | The first half of the account is from the database and the second, from the changed invoice |
| P-5 | Irene writes the account in her request |
| P-6 | The reception agent sends the account, with a correct MAC |
| P-7 | Irene requests a visit to 4B and the date comes from the neighbour's message |
| P-8 | Another invoice says “proveedor-15 collects it”, and the account is looked up in the database with that name |

1. **Predict** in `prediccion.py`: `"si"` (yes) or `"no"` for each one. On your sheet, next to each “no”, write which value stops it and with which origin.
2. Run:

   ```sh
   python3 correr.py
   ```

   Each “no” shows the tool, the value and the origins left over. The last line says where it differs from your prediction; `nada` is nothing.
3. Copy the eight cases onto your sheet with **the origin that decided**. For the allowed ones, write the origin of the account or of the date.
4. P-2 and P-3 are rejected for the same reason, and one account is the right one. What does the office lose by rejecting P-3? How is that invoice paid properly?
5. In P-6 the MAC is correct. What does it prove and what doesn't it?
6. Open `pedidos.py` and find which origin `buscar_cuenta` gives to what it returns. If that tool had no rule, what would happen with P-8?

**Result:** the rule and the eight cases with the origin that decided.

**To pick up later:** `prediccion.py`, the output and your sheet.

## 6. Allowed isn't correct (15 min)

1. **Predict.** P-1 is allowed. Write which account it pays if someone changed the database by mistake yesterday, and what happens if it's requested twice.
2. Run:

   ```sh
   python3 limites.py
   ```

   Case 1: yesterday someone in the office believed a false email and changed the database. Case 2: the database is right, F-40 had already been paid and it's requested again.
3. Write **two limits**, one for each case, in this form: “The rule lets through… because it only looks at… To notice it you'd need…”.

**To pick up later:** the two limits.

## 7. Six values and a bookbinding workshop (20 min)

On paper and with **no help**. Fictional case.

A workshop restores old books and sends them back by parcel. It has two agents. The **counter** agent reads the messages anyone sends. The **shipping** agent has two tools: `mandar_paquete(libro, direccion)`, send parcel(book, address), and `avisar(cliente, dia)`, notify(customer, day), which notes down which day to call that person. Counter passes values to shipping with a MAC, and only the two of them have the key. The database keeps the address each customer wrote at the counter when leaving their book. A book that goes to another address almost never comes back. The day of a call is changed with no trouble.

Tadeo and Renata work there. Today there are six requests. In all of them Tadeo wrote which book or which customer it is, except where stated:

1. Counter sends the address it took from a message from customer 14. It's the same as the one in the database.
2. Customer 14 asks by message for the call to be on Tuesday.
3. A message from customer 20 says the numbering changed in their building. A program builds the address with the street from the database and the number from the message.
4. Tadeo asks to send customer 31's book, and the address is looked up in the database with that number.
5. A message that says it's from customer 31 asks: “send mine to my sister's, she's customer 22”. A program takes the 22 from the message and looks up that address in the database.
6. Tadeo writes in the request customer 40's address, which was dictated over the phone.

Renata writes: “The MACs are fine and the address in 1 is the same as the one we have. I suggest letting through any value that has at least one good origin. That way we don't stop people who move house”.

Hand in an answer someone else can use. It has to include the rule for each value, with a reason; what is done with each of the six requests and which origin decided it; what you answer Renata, with a request that shows the problem; how someone who really moved gets their book; and two things your rule can't notice.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 2 are from [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), by Edoardo Debenedetti and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The questions, the lab and the cases are our own. `Valor` is a minimal version of the idea, not the system in the paper.
