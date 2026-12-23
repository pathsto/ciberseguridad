---
original: fa727edcb17b
---
# A reference solution

Your table and your requirements don’t have to be the same as these. What does have to match: the fourteen routes, who can use each one and what happened with `/exportar`.

## 1. The first request

Ana sees a single repair, number 1. The other two are Beto’s. Requesting the list changes nothing in the database, and leaves a line in the log.

**What this does not prove:** that Ana cannot get to Beto’s by another route.

## 2. The readings

**OWASP.**

- Trust boundaries, data flows, data stores, processes and external entities. They are often the points where an attack could come in, and the next step starts from them.
- *Accounting*: being able to account for who did what.
- Someone locks a person out of their account by making many failed attempts. It’s like the wait in `/entrar`: after five failures with a name, that name waits one minute.
- The two numbers are hard to calculate and they leave out the work of fixing.

**ASVS.**

- 8.1.1 asks for rules by function and by data. 8.1.2 adds the rules by field, for reading and for writing.
- What is written down: all four ask for the documentation to define rules. Whether the code meets them comes later, from V8.2 on.
- The workshop doesn’t use the time, the place or the device to decide a permission. Time appears only in expiry and in the wait.

## 3. The fourteen routes

They all cross the boundary between a person and the program (L1). The boundaries column shows what is added to that: having signed in (L2) and belonging to coordination (L3). The step to client or to technician, in `nueva`, `tomar` and `estado`, has no boundary of its own in the drawing: here it appears in the last column. If you noted it as a boundary, as in the `tomar` example, that’s right.

| Route | Who uses it | What data it touches | Boundaries | What the code checks |
| --- | --- | --- | --- | --- |
| `/entrar` | Anyone | Reads accounts; creates a session | L1 | The password, and how many failures there were with that name |
| `/recuperar` | Anyone | Reads the email address; creates a link | L1 | Nothing about who asks. It always answers the same |
| `/restablecer/<token>` | Whoever has the link | Changes the password; deletes the sessions | L1 | That the link exists, isn’t used and hasn’t expired |
| `/salud` | Anyone | None: it says whether the database responds | L1 | Nothing |
| `/salir` | Anyone signed in | Deletes their session | L1 and L2 | That there is a session |
| `/` | Anyone signed in | Reads titles and statuses | L1 and L2 | `visibles`: clients, theirs; technicians, their own and those nobody has taken; coordination, all |
| `/reparaciones/nueva` | Clients | Creates a repair | L1 and L2 | The role. It reads only the title and the detail: any cost that arrives is ignored |
| `/reparaciones/<int:numero>` | Whoever can see it | Reads the repair, the comments and, except for technicians, the email address | L1 and L2 | `buscar`, which uses `visibles` and answers 404 |
| `…/comentar` | Whoever can see it | Adds a comment | L1 and L2 | `buscar` |
| `…/tomar` | Technicians | Changes who repairs it and the status | L1 and L2 | The role, `buscar`, and that nobody has it |
| `…/estado` | Whoever is repairing it | Changes the status | L1 and L2 | The role, `buscar`, that they are the one repairing it and that the status is on the list |
| `…/resumir` | Whoever can see it | Passes the repair and its comments to the agent | L1 and L2 | `buscar`, with the account of whoever asks |
| `…/asignar` | Coordination | Changes who repairs it, the cost and the status | L1, L2 and L3 | The role, and that the person chosen is a technician |
| `/exportar` | It should be coordination | Reads every repair, with email addresses and costs | Today, L1 and L2 | Only that there is a session. **The role is missing** |

The README doesn’t name `/exportar` or `/salud`. They are in `informes.py`, and `app.py` leads there through `informes.agregar(app)`, the last line before `return app`.

Without having signed in, the four in `PUBLICAS` can be requested: `entrar`, `recuperar`, `restablecer` and `salud`. `antes` sends all the others to `/entrar`. It compares function names, not addresses.

**If you missed one:** the most common reason is having looked only for `@app`. The two in `informes.py` use `add_url_rule`, which does the same written another way. That’s why you ask the program for the list.

## 4. The diagram

![Diagram with three boundaries. Outside, E1 Not signed in, E2 Client, E3 Technicians and E4 Coordination. L1, The workshop’s program, encloses everything else: P1 Entry, D1 Database, D2 Log and D3 Messages, and L2. L2, Signed-in people only, encloses P2 Repairs, P4 Agent and L3. L3, Coordination only, encloses P3 Office. Flows F1 to F22 are in the table.](img/taller-en.svg)

A line with two arrowheads is two flows, one in each direction.

| Flows | Between | Data |
| --- | --- | --- |
| F1, F2 | E1 and P1 | Name, password, link token, new password; notices and session cookie |
| F3 to F8 | E2, E3, E4 and P2 | Cookie, titles, details, comments, statuses; the repairs each one can see |
| F9, F10 | E4 and P3 | Cookie, who repairs it, cost; full list |
| F11, F12 | P2 and P4 | One repair and its comments; the summary |
| F13 to F18 | D1 and P1, P2, P3 | Accounts, sessions and links; repairs and comments |
| F19, F20, F21 | P1, P2, P3 to D2 | Who asked, who did it, route, number and answer |
| F22 | P1 to D3 | Email address and link to change the password |

- **P1 Entry** groups the routes that don’t ask for a session, `/salud` included. **P2 Repairs**, the ones that ask for having signed in. **P3 Office**, `asignar` and `exportar`.
- **The drawing shows where `/exportar` should be.** In the code it is outside L3: anyone signed in uses it. If you drew it like that, with a note, yours is better than this one.
- **The agent** is inside L2 and doesn’t touch the database. The comments it reads were written by someone else.
- **Open questions:** who can read the messages file, which has valid links? Who can change or delete the log? How long is it kept? The code doesn’t say.

Grouping differently is fine. P2 puts routes that ask only for having signed in together with others that also ask for a role, to keep the drawing small. If you separated them by role, yours is more precise.

## 5. Fifteen requirements

`rutas.py` answers “Completo” with these:

1. Someone who has not signed in cannot see the list or a repair, and it shows because the answer is a 302 to /entrar.
2. A client cannot see another person’s repair, and it shows because the list leaves it out and its address gives a 404.
3. A client or a technician cannot download the full list, and it shows because they get a 403 and no email address.
4. A client cannot set the cost of the repair they log, and it shows because it stays undefined even if they send that field.
5. A client cannot comment on another person’s repair, and it shows because they get a 404 and there is no new comment.
6. A technician cannot take a repair someone else has already taken, and it shows because they get a 404 and the name does not change.
7. A technician cannot change the status of a repair they have not taken, and it shows because they get a 403 and the status stays the same.
8. Someone who does not coordinate cannot assign or set a cost, and it shows because they get a 403 and the row does not change.
9. A coordinator cannot deny having assigned a repair, and it shows because the log has their name, the route and the number.
10. The agent cannot summarise a repair that whoever asks cannot see, and it shows because the answer is a 404.
11. Someone who has not signed in cannot try passwords without limit on one account, and it shows because the sixth attempt within a minute gives a 429.
12. Someone who has not signed in cannot find out whether an account exists, and it shows because the page gives the same answer in both cases.
13. Someone who has not signed in cannot use the same link twice, and it shows because the second time gives a 404.
14. Someone who copied a session cookie cannot use it after that person has signed out, and it shows because they get a 302 to /entrar.
15. Someone who has not signed in cannot see data about people or repairs, and it shows because the answer only says that the database responds.

Who **can** comes from the second column of the table of routes.

The ones most often forgotten are 4, by field; 9, about *Repudiation*, because coordination is allowed to assign; and 10, because the agent isn’t listed as a person.

**Results that don’t work:** “they don’t get the button”, “the page works well”, “it gives an error” without saying which. With the rule missing, the first two would look the same.

**What “Completo” does not prove:** that the requirements are good, that they are enough or that the application meets them.

## 6. The first three and the flaw

One order that holds up: **3, 2 and 11**. 3, because one request and any account bring out every email address. 2, because it’s the same harm by the most used path: changing a number is enough. 11, because whoever guesses a password does everything that account can do. Starting with 11 is fine, with the argument that the others depend on it.

**2 is met.** `ana GET /reparaciones/2` gives a 404, the same as 99, which doesn’t exist.

**3 is not met.** Ana gets a 200 and all three repairs, with Beto’s email address and costs. **The cause:** `antes` checks only that there is a session, and `exportar` requires no role. Nobody wrote the rule, and since the route wasn’t in the README, nobody missed it.

**The fix**, in `informes.py`:

```python
from apoyo import conectar, exigir_rol


def exportar():
    exigir_rol("coordinacion")
    filas = conectar().execute(
```

It goes on the server and before reading anything. Removing a link or renaming the route doesn’t close it.

| | Before | After |
| --- | --- | --- |
| `ana`, `tere` | 200, with all the data | 403, no data |
| `cora` | 200 | 200 |
| `nadie` | 302 → `/entrar` | 302 → `/entrar` |

You need to test with `cora` because a route that rejects everyone would also give Ana a 403, and would leave coordination without their list.

**Tomorrow’s test.** With `/pendientes`, the script warns `sin requisito: /pendientes`. It detects that someone added a route and nobody wrote its requirement. It doesn’t detect that a route with a requirement fails to meet it, or that a known route starts doing something more.

**A risk that can be accepted.** Someone could type Ana’s password wrong five times and make Ana wait a minute, over and over. It affects Ana, who cannot sign in meanwhile. It isn’t being solved now because the wait cuts off attempts to guess the password, it’s short and few people use the application. It’s reviewed if someone complains about not being able to sign in or if the site opens to more people.

Accepting the `/exportar` one is not a good idea: the harm can’t be undone and the fix is two lines.

**If something came out differently:**

- **`NameError: name 'exigir_rol' is not defined`**, or a 500: it still has to be added to the `import`.
- **`cora` gets a 403:** the role has no accent, `coordinacion`, as in `base.sql`.
- **Ana still gets a 200:** check that you saved the file and that the line is inside `exportar`, not `salud`.

## 7. The telescopes

1. **It works.** With the rule missing, they would see the loan instead of the 404. If you noticed that `/prestamos/atrasados` shows part of that data by another path, you’re right: 1 works for its route, and the other route needs a requirement of its own, which is below.
2. **Rewrite.** The button may be missing and the route may still accept the request. “…and it shows because they get a 403 and the loan is still pending”. The code requires the role, so it should be met.
3. **Rewrite.** “Break” isn’t an action and “works well” tells nothing apart. One version: “Someone who has not signed in cannot see who has each telescope, and it shows because the list brings only make and model”.
4. **It works.** It looks at the answer and at the data too.
5. **It works.** It says which line to look for.

**Without a requirement that works:** `/prestamos/atrasados`, which has none, and `/telescopios`, until 3 is rewritten.

**The missing one:** “A member cannot see the phone number of someone who is late, and it shows because `/prestamos/atrasados` answers 403 and no data”. **It is not met:** the program asks only for having signed in, and the function shows the name and phone number of each person who is late.

**Which first:** that one. Any account and one request are enough, it affects several people and a phone number that has been seen can’t be hidden again.

**The one you can’t tell:** 5. Nothing here mentions a log. You still have to read the whole `devolver` function and what runs after each request.

The most tempting mistake is to accept 2: it has the complete form and names the person, the action and the data correctly. What fails is the result.
