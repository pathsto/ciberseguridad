---
original: b3f9991e33d9
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** statements 8 and 9 in part 2 do not count, nor do ways in c, d, e and f in part 3, with their cuts and their tests. Each objective is “achieved” with the rest.
-->

## 1. What happened with game 118

One paragraph, among many possible ones:

> At 9:51:40, from session 23 of the `ismael` account, `118;blancas` was added (A2, A3, F1). That session was closed at 11:10 (A4). At 12:17:30, from session 21, which had started at 9:02 with the `gaspar` account (A1), someone used `su` and `ismael`'s password to switch to that account (A6). At 12:18:43 they asked, with `ismael`'s sudo rule, to add a line to the file (A7, J1), which was opened one second later (A8). Between 12:00 and 13:00 `118;negras` appeared (F2), and the last modification is from 12:18:44 (F3). Since the last one counts, the league shows that Black won. The logs do not say who was using session 21, how they got the password or what the right result is.

In A8, `uid=root` says which permission `tee` was running with; `auid=gaspar`, which account the session started with. In J1, `_UID=ismael` is the account taken with `su`. All three facts are true at once.

**Objective 1 is “achieved”** if both entries are there, each with its session, the switch to `ismael` with A6, and something important that is not known. Saying “the `gaspar` account did it” is fine. Saying “Gaspar did it” as a fact is not.

## 2. The ten statements

| | Category | What decides it, or what is missing |
| --- | --- | --- |
| 1 | proved | A8 has `ses=21`, which started in A1. F2 and F3 tie that opening to the line |
| 2 | refuted | A8: `auid=gaspar ses=21` |
| 3 | not enough | Who was using session 21. A camera, for example, or someone who was there |
| 4 | proved | A6: `su` asks for `ismael`'s password and says `success` |
| 5 | refuted | A8: it was session 21. Session 23 was already closed (A4) |
| 6 | refuted | J2: the process was `logger`, with the `berta` account, from session 24 |
| 7 | not enough | What it was sent for: ask, or find a message that says so |
| 8 | proved | K4, twelve minutes after the departure |
| 9 | not enough | The log of `actas`. K4 says a ticket was issued, not that it was used |
| 10 | refuted | F3: the last modification is from 12:18:44, earlier than A10 |

The ones most often disputed:

- **3.** Everything happened in Gaspar's session. But someone else can use an open session, and the account is not the person.
- **6 and 7.** Whoever sent the message chose the name `posiciones`. That contradicts 6. It does not say why they did it, and there can be an ordinary explanation.
- **10.** Opening for writing is not writing.

**Objective 2 is “achieved”** if all ten match, each with its line, and if each “not enough” has a fact that would decide it.

## 3. Which access to withdraw

**a and b:**

| | Does it work? | Until when? | Why the departure cut it or not | How to cut it |
| --- | --- | --- | --- | --- |
| a | no | — | On login, SSH looks at whether the account is expired | Already done |
| b | **yes** | No date | The expiry is looked at on login, and this session started earlier | Close session 21: `loginctl terminate-session 21` |
| c | no | — | `-allow_tix` stops the initial ticket. K3 shows it | Already done |
| d | **yes** | 19:04 | `pagos` looks at the ticket and its list. The departure touched neither | Take Gaspar off the list of `pagos` |
| e | **yes** | 19:04 | The same in `actas`. With the initial ticket in K1, this one could be requested after the departure | Take Gaspar off the list of `actas` |
| f | **yes** | No date | `sala` looked at the ticket once, at 10:20 | Block Gaspar in `sala` **and** close the connection |
| g | **yes** | 14:55 | The gate looks at the permit and its list, which is empty | Put `t-61` on the list of withdrawn permits |
| h | **yes** | 21:30 | The session belongs to `tablas`, which does not ask again | Close Gaspar's session in `tablas` |
| i | **yes** | Until the password is changed | The departure was about `gaspar`, and this is another account | Ismael changes the password |

None of these cuts affects anyone else, except the last one: Ismael has to use the new password. In g, the agent keeps working with other permits.

In d and e, a service can accept the ticket for a few more minutes, because of clock tolerance.

Two that are often missed:

- **f.** Closing the connection is not enough. `-allow_tix` stops the initial ticket, and the one in K1 can still be used until 19:04 to ask for others: that is how K4 came out. With one for `sala`, Gaspar gets back in.
- **i.** It is easy to look only at what carries Gaspar's name. At 12:17 that password was used from Gaspar's session.

Changing the key of `pagos` also cuts the ticket in K2. It forces everyone to ask for another one, and with K1 Gaspar can ask for a new one. The list is better.

**c. A possible order:**

1. Keep what can be lost: a copy of `resultados.csv` as it is, the logs and the list of open sessions and processes.
2. Tell Ismael through another channel. Ismael changes the password. Check that there is no other session of `ismael`.
3. Close session 21.
4. Take Gaspar off the lists of `pagos` and `actas`, and block Gaspar in `sala`.
5. Close the `sala` connection and the `tablas` session.
6. Withdraw `t-61` and review what the agent wrote in `abril.csv`.
7. Ask Ismael what the result of game 118 is. Correct it with a new line, without deleting the others.

If session 21 is closed first and the password is left for later, whoever knows it gets back in as `ismael`.

**Ismael's account** stays open: someone used it, and nothing shows it was Ismael. **Berta's** does too. J2 shows that a message was sent from Berta's session under another name. It does not show that Berta changed the file. Ask.

**d. Tests:**

| It has to fail | It has to work |
| --- | --- |
| Getting into `torre` as `ismael` with the old password | Ismael gets in with the new one and adds a result |
| Using `pagos` with the ticket in K2 | Berta uses `pagos` |
| Connecting to `sala` again as Gaspar | `agente-fixture` reads the fixture with a new permit from someone else |
| A request to the gate with `t-61` | `posiciones` builds the table |

The request with `t-61` is tested before 14:55, and the ticket in K2, before 19:04. Later on they fail because they expired, and the test says nothing about your cut.

Checking that the old `tablas` session no longer gets in works too.

**Objective 3 is “achieved”** if:

- the nine ways in match, with their time and their why;
- each one that works has a cut that really cuts it, and `sala` has both;
- you kept evidence before cutting, and `ismael`'s password changes before session 21 is closed or right after;
- Ismael and Berta can keep working, or you limited Berta with a reason that does not assume guilt;
- there are three tests that fail and three that work, true with what you decided.

## 4. The gate

**a. A function that meets the rules:**

```python
def decide(header, claims, caller, permission, now, withdrawn):
    if str(header.get("typ")).lower() not in ("at+jwt", "application/at+jwt"):
        return False
    if claims.get("iss") != ISSUER:
        return False
    audience = claims.get("aud")
    if isinstance(audience, str):
        audience = [audience]
    if not audience or "fixture" not in audience:
        return False
    if "exp" not in claims or now >= claims["exp"]:
        return False
    if "act" in claims:
        actor = claims["act"].get("sub")
    else:
        actor = claims.get("sub")
    if actor is None or actor != caller:
        return False
    if permission not in claims.get("scope", "").split():
        return False
    if withdrawn is None or "jti" not in claims or claims["jti"] in withdrawn:
        return False
    return True
```

Yours can be different. What matters is that it passes these cases.

**b. 26 cases.** Replace the five in `gate.py` with these and run `python3 gate.py`. With your function, they all have to say `ok`. If you do not have Python, follow by hand the fourteen in the table below and the ones that expect `True`:

```python
case("the 14:30 permit", True)
case("an identity token", False, typ="JWT")
case("no type", False, typ=MISSING)
case("the type in upper case", True, typ="AT+JWT")
case("the long form of the type", True, typ="application/at+jwt")
case("another issuer that starts the same", False, iss=ISSUER + "-juvenil")
case("no issuer", False, iss=MISSING)
case("a similar audience", False, aud="fixture-juvenil")
case("audience in a list", True, aud=["actas", "fixture"])
case("a list without fixture", False, aud=["fixture-juvenil"])
case("no audience", False, aud=MISSING)
case("one minute before expiring", True, now=894)
case("at the exact expiry time", False, now=895)
case("no expiry", False, exp=MISSING)
case("another agent brings it", False, caller="agente-avisos")
case("the person brings it, and it is the agent's", False, caller="gaspar")
case("no actor, its owner uses it", True, caller="gaspar", act=MISSING)
case("no actor, someone else brings it", False, caller="agente-avisos", act=MISSING)
case("a permission that starts the same", False, scope="fixture:read-drafts")
case("no permissions", False, scope=MISSING)
case("withdrawn", False, withdrawn=["t-61"])
case("another one was withdrawn", True, withdrawn=["t-60"])
case("the list could not be read", False, withdrawn=None)
case("no number", False, jti=MISSING)
case("a type that ends the same", False, typ="not-at+jwt")
case("an actor without a name", False, caller="gaspar", act={})
```

Today's program gives `CHECK` on fourteen:

| Case | What it does today | Why |
| --- | --- | --- |
| no type | accepts it | It rejects a bad one instead of asking for the good one |
| another issuer that starts the same | accepts it | `startswith` looks only at the beginning |
| a similar audience | accepts it | `in`, on a text, looks for a piece |
| at the exact expiry time | accepts it | `>` instead of `>=` |
| no actor, someone else brings it | accepts it | Without `act` it does not compare the caller |
| a permission that starts the same | accepts it | `in`, on a text again |
| the list could not be read | accepts it | `None` counts as “there is no list” |
| no number | accepts it | With an empty list it does not even look at `jti` |
| a type that ends the same | accepts it | It only rejects the type “JWT” |
| an actor without a name | accepts it | An empty `act` counts as if it were not there |
| no issuer, no audience, no expiry, no permissions | crashes | `claims["…"]` fails if the claim is not there |

**c.** From the moment the gate sees the list, it rejects whatever is requested with `t-61`. Without the list, it would work until 14:55. What the agent already wrote stays written. `abril.csv` has to be reviewed: P2 is from 14:20, after the departure, and it was carried out because the gate had not found out.

**Objective 4 is “achieved”** if your function gives `ok` on all 26, run or followed by hand as described above, if your eight cases expect the right thing, if six fail with today's program for different reasons and if you answered c.

## What to do next

If all four are “achieved”, pick one fact from each, check it and close the challenge. If one is “not yet”, fix that part and compare again.

If an assistant told you something else, ask it for the exact line or case and check it yourself.

To see whether you understood it, answer without looking: what would change in the table in part 3 if tickets lasted one hour? And if Ismael got in only with a key and the password were locked?

> **Source:** what the auid is and what each line records, from [auditctl(8)](https://manpages.debian.org/trixie/auditd/auditctl.8.en.html) and [pam_loginuid(8)](https://manpages.debian.org/trixie/libpam-runtime/pam_loginuid.8.en.html); the fields with an underscore, from [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html); `-allow_tix`, from MIT's [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html); lent permits, from [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1; the type `at+jwt`, from [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html), §2.1 and §4, and `aud`, `exp` and `jti`, from [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html), §4.1. They are only linked. On December 23, 2026 we ran the function and the cases with Python, and repeated on Ubuntu 24.04 the switch from one account to another with `su` and `sudo`: the audit log and the journal kept the account and the session from the start. The tickets were followed by hand, with what the class 12 lab shows.
