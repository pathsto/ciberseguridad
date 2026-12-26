---
original: 942c4efeef3e
---

# Challenge 3 · Reconstruct who acted and decide which access to withdraw

It covers classes 11 to 14 and can be solved with what you have seen up to class 14.

**If you did only the essential classes, there is a shorter version.** Kerberos uses class 12, to go deeper: you can skip statements 8 and 9 in part 2 and ways in c, d, e and f in part 3. Do everything else. Validate with “essential”.

In a chess league the result of a game changed, and on the same day someone stopped working there. You reconstruct what happened, decide what is proved, find which access was left open and fix the program that accepts an agent's permits. You validate your work with an agent or with the solution for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The readings of classes 11 to 14 and the pages they link to are fine. The assistant comes in only to validate.
- **Where to do it.** Parts 1 to 3, on paper or in a text file. Part 4 uses Python 3.9 or later, with nothing else to install. If you do not have it, you can write the function and follow the cases by hand.
- **How long it takes.** Around three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to the next class or to the project even if you have not finished it.

## The case

Fictional case. The names are in Spanish. A correspondence chess league keeps its results on the machine `torre` (rook), with Debian 13. Today is Wednesday, March 10, 2027, and it is 14:30. All times are in UTC and the clocks agree.

| Who | What they do |
| --- | --- |
| Ismael, account `ismael` | Arbiter. The only person who enters results |
| Berta, account `berta` | Treasurer |
| Gaspar, account `gaspar` | Put together the fixture, the calendar of games. Left the league today at 14:00 |
| `agente-fixture` | An agent that works with lent permits |
| `agente-avisos` (notices) | Another agent |
| `posiciones` (standings) | A service on `torre`. It reads the results and builds the table |

**The file.** `/srv/liga/resultados.csv` belongs to root, and the other accounts only read it. Each line is a game and who won, `blancas` (White) or `negras` (Black). If a game appears twice, the last one counts. Ismael adds lines with this sudo rule, which asks for Ismael's own password:

```text
ismael ALL=(root) /usr/bin/tee -a /srv/liga/resultados.csv
```

**The logs.** Those of `torre`, the KDC and the gate are **complete from 8:00 on**. They are copied at once to another machine that none of these accounts can enter, and nobody changed them. An audit rule has been watching `resultados.csv` since before 8:00 and records every time it is opened for writing. The lines are cut down.

### `torre`, audit

```text
A1  09:02:11  LOGIN      auid=gaspar ses=21
A2  09:48:05  LOGIN      auid=ismael ses=23
A3  09:51:40  SYSCALL    openat O_WRONLY|O_APPEND  auid=ismael uid=root ses=23 comm=tee
A4  11:10:26  USER_END   auid=ismael ses=23   (the session was closed)
A5  11:42:50  LOGIN      auid=berta ses=24
A6  12:17:30  USER_AUTH  auid=gaspar uid=gaspar ses=21 acct=ismael exe=/usr/bin/su res=success
A7  12:18:43  USER_CMD   auid=gaspar uid=ismael ses=21 cmd=tee -a /srv/liga/resultados.csv exe=/usr/bin/sudo res=success
A8  12:18:44  SYSCALL    openat O_WRONLY|O_APPEND  auid=gaspar uid=root ses=21 comm=tee
A9  12:19:30  USER_END   auid=gaspar ses=21 acct=ismael exe=/usr/bin/su   (the su shell was closed)
A10 12:30:00  SYSCALL    openat O_RDWR  auid=unset uid=root ses=unset ppid=1 comm=posiciones
```

`su ismael` opens a shell as `ismael` and asks for **`ismael`'s password**. Sessions 21 and 24 are still open.

### `torre`, journal

```text
J1  12:18:43  SYSLOG_IDENTIFIER=sudo        _COMM=sudo    _UID=ismael  _AUDIT_LOGINUID=gaspar  _AUDIT_SESSION=21
              MESSAGE=ismael : COMMAND=/usr/bin/tee -a /srv/liga/resultados.csv
J2  12:33:09  SYSLOG_IDENTIFIER=posiciones  _COMM=logger  _UID=berta   _AUDIT_LOGINUID=berta   _AUDIT_SESSION=24
              MESSAGE=game 118 corrected by ismael
```

### The file

There is an automatic copy every hour on the hour. Nobody altered the file's date by hand. Between one copy and the next, this is everything that changed:

```text
F1  from 09:00 to 10:00   118;blancas was added
F2  from 12:00 to 13:00   118;negras was added
F3  at 14:30, stat says   Modify: 2027-03-10 12:18:44
```

### The KDC

```text
K1  09:04:00  gaspar  initial ticket, expires 19:04:00, not renewable
K2  09:10:22  gaspar  ticket for pagos, expires 19:04:00
K3  14:06:40  gaspar  asks for an initial ticket: CLIENT LOCKED OUT
K4  14:12:05  gaspar  ticket for actas, expires 19:04:00
```

### The fixture's gate

It is the program that decides each request from the agents. At 13:40 Gaspar lent `agente-fixture` the permit `t-61`: `sub` is `gaspar`, `act` is `agente-fixture`, it allows reading and writing the fixture, and it expires at 14:55.

```text
P1  13:55  requested by gaspar  done by agente-fixture  write abril.csv  t-61  carried out
P2  14:20  requested by gaspar  done by agente-fixture  write abril.csv  t-61  carried out
P3  14:25  called by agente-avisos                      read abril.csv   t-61  rejected: actor
```

### The departure and what was left

At 14:00 two things were done, and nothing else:

```text
torre   usermod -L -e 1 gaspar
KDC     kadmin.local modify_principal -allow_tix gaspar
```

This is what is known about each place where Gaspar worked:

- **`torre`** accepts a key or a password over SSH. Gaspar got in with a key.
- **`pagos` (payments) and `actas` (minutes)** check the ticket on every request, and then a list of people of their own. Gaspar is on both lists.
- **`sala`** (room), the messaging program, checks the ticket only on connecting. Gaspar has been connected since 10:20. It has no list of people. Whoever administers it can do two things, separately: block a person, which stops their new connections, and close an open connection.
- **`tablas`** (draws) is a web application. Gaspar logged in at 9:30 with the league account, and the application opened its own session, which lasts 12 hours from login. It never asks anyone again, and whoever administers it can close it. The league's login page checks the password with the KDC every time.
- **The gate** has a list of withdrawn permits. Today it is empty.

## What you have to do

### 1. What happened with game 118

Write a paragraph that tells it in order, with the lines that show it. It has to say from which session each change was made, with which account, and how that account was reached. End it with something important that these logs do not say.

### 2. Ten statements

For each one: **proved**, if a line shows it; **refuted**, if a line contradicts it; or **not enough**, if it cannot be decided with what there is. Name the line that decides it. For “not enough”, which fact would be needed.

1. `118;negras` was added from a session that had started with the `gaspar` account.
2. The 12:18 change was made by a process that did not come from any session.
3. Gaspar, the person, wrote `118;negras`.
4. `ismael`'s correct password was used from session 21.
5. `118;negras` was entered from the session Ismael opened at 9:48.
6. Line J2 was sent by the `posiciones` service.
7. Line J2 was sent to cover up the change.
8. After the departure, the KDC issued a ticket in the name of `gaspar`.
9. The minutes were read with the ticket in K4.
10. At 12:30, `posiciones` changed the content of `resultados.csv`.

### 3. Which access to withdraw

**a.** It is 14:30 and nobody does anything else. For each way in: does it still work?, until when?, why did the departure cut it or not?

| | Way in |
| --- | --- |
| a | Getting into `torre` over SSH with Gaspar's key |
| b | Session 21, which is already open |
| c | Asking for an initial ticket with Gaspar's password |
| d | `pagos`, with the ticket in K2 |
| e | `actas`, with the ticket in K4 |
| f | `sala` |
| g | The permit `t-61`, through `agente-fixture` |
| h | `tablas` |
| i | Getting into `torre` over SSH as `ismael`, with its password |

**b.** For each way in that works: how you cut it now and who else it affects. If you can, choose one that affects nobody else.

**c.** In which order you do it, what you keep before that and what you do with Ismael's and Berta's accounts.

**d.** At least six tests for afterwards, with what you expect to see: three that have to fail and three that have to keep working.

### 4. The gate

Another piece checks the permit's signature first. The function `decide` looks at the rest and answers `True` or `False`. This is today's program, `gate.py`, with its five cases. Times are in minutes since 0:00: 870 is 14:30 and 895, 14:55.

```python
ISSUER = "https://entrada.example/liga"

def decide(header, claims, caller, permission, now, withdrawn):
    if header.get("typ") == "JWT":
        return False
    if not claims["iss"].startswith(ISSUER):
        return False
    if "fixture" not in claims["aud"]:
        return False
    if now > claims["exp"]:
        return False
    if claims.get("act") and claims["act"]["sub"] != caller:
        return False
    if permission not in claims["scope"]:
        return False
    if withdrawn and claims["jti"] in withdrawn:
        return False
    return True

MISSING = object()

def case(name, expected, typ="at+jwt", caller="agente-fixture",
         permission="fixture:read", now=870, withdrawn=(), **changes):
    claims = {"iss": ISSUER, "sub": "gaspar", "act": {"sub": "agente-fixture"},
              "aud": "fixture", "scope": "fixture:read fixture:write",
              "exp": 895, "jti": "t-61"}
    claims.update(changes)
    claims = {k: v for k, v in claims.items() if v is not MISSING}
    header = {} if typ is MISSING else {"typ": typ}
    try:
        got = decide(header, claims, caller, permission, now, withdrawn)
    except Exception as error:
        got = "crashed: " + type(error).__name__
    print("ok     " if got is expected else "CHECK  ", name, "->", got)

case("the 14:30 permit", True)
case("an identity token", False, typ="JWT")
case("another issuer", False, iss="https://entrada.example/club")
case("expired a while ago", False, now=960)
case("withdrawn", False, withdrawn=["t-61"])
```

All five come out `ok`, and even so the program accepts permits it should not. A new case is added in one line. `MISSING` removes a claim: `case("no issuer", False, iss=MISSING)`.

**What `decide` has to do.** It answers `True` only if all of this holds:

1. `typ` is `at+jwt` or `application/at+jwt`, in upper or lower case.
2. `iss` is exactly `ISSUER`.
3. `aud` is the text `fixture`, or a list that contains it.
4. `exp` is there and has not been reached. At the exact time of `exp`, it is no longer valid.
5. The caller is the one who can use it: if there is `act`, the `sub` inside it; if not, the `sub` of the permit.
6. The requested permission is there, whole, in `scope`, which is a text with the permissions separated by spaces.
7. `jti` is there and is not in `withdrawn`. If `withdrawn` is `None`, the list could not be read: it rejects.

If a claim it needs is missing, it rejects and does not crash. The claims that are there have the expected type of data: there is no need to check it.

- **a.** Write `decide`, corrected.
- **b.** Add at least eight cases: six that today's program decides wrongly or crashes on, each for a different reason, and two that have to give `True`. Run all thirteen and paste the output. If you followed them by hand, say so.
- **c.** What does withdrawing `t-61` at 14:31 change at the gate? What happens to what `agente-fixture` already wrote?

## What you need to achieve

1. **You reconstruct the change** without mixing up the account, the session and the person.
2. **You separate what is proved** from what is refuted and from what is not enough, with the line that decides it.
3. **You withdraw what was left open,** in an order that works and without cutting off those who keep working.
4. **The gate meets the seven rules** and your cases show it.

## What you submit

A single text with the four numbered parts, with the function and the output of the cases.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** the results are inside.
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific fact from your work. If something is missing, it names everything that is missing and gives you a hint, not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can accuse someone without proof, make up a rule or say it ran a program it did not run. Do not believe it without looking:

- **If it says something is proved,** ask for the line and read whether it says that or the agent is assuming it.
- **If it says a way in no longer works,** ask who decides at that moment and whether they look at the fact that changed.
- **If it says your function fails,** ask for the exact case, add it with `case(…)` and run it yourself.
- **If it says “achieved” for part 4,** change one rule in your function on purpose and see whether your cases notice.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the answers, a function that meets the rules, 26 cases to run with yours and how to decide whether yours works too. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific fact that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know whose line it is when it says `uid=root`.** Look at which account the session started with. Go back to [reading 1 of class 11](../../clases/11-quien-hizo-que/lectura-1.en.md).
- **A line says it comes from a service.** Look at who chose that name. Go back to [reading 2 of class 11](../../clases/11-quien-hizo-que/lectura-2.en.md).
- **You do not know whether the departure cut something.** Ask the two questions in [reading 3 of class 12](../../clases/12-directorio-y-kerberos/lectura-3.en.md).
- **You do not understand what a claim checks.** Go back to [reading 2 of class 13](../../clases/13-entrar-con-otra-cuenta/lectura-2.en.md).
- **You do not know who can use the permit.** Go back to [reading 2 of class 14](../../clases/14-servicio-y-agente/lectura-2.en.md).
- **Python shows an error at the start.** Read the last line: it says what and on which line. It is usually a parenthesis or the indentation.
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open `comparar.en.md` and read only the part you are stuck on.

> **Source:** the case, the logs and the program are our own; the logs imitate the format of real ones and are cut down. `act` and the lent permit, from [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1, and the type `at+jwt`, from [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html), §2.1; they are only linked. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
