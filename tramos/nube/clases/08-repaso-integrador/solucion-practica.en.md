---
original: 6c3c47d2658c
---
# Solution: finding what moved

Your case has another number and other changes: `python3 nube.py respuesta practica` gives you yours. Here is the method, with case number 8. The outputs are from this lab. To see it on your computer, rename your folder `trabajo/practica/` and run `python3 nube.py armar en --numero 8`.

## 1. OWASP's guide

1. *Ghost resources* are resources that are hard to detect and observe, and they come mostly from the ones with no tag. Besides drift, they “can add to billing costs, make maintenance difficult, and affect the reliability”.
2. A new set of infrastructure is built from the updated specification, and the previous one is taken out of service. The one that is running isn't retouched.
3. When the infrastructure is created: “while provisioning”. Afterwards they are for assessing risks, looking for the cause of an incident and identifying threats.
4. They need what was decided. Without it they can see that something changed, and not whether it is wrong. It is our own answer: other words are fine.

## 2. The ten requests

```text
request predicted               obtained                what decided                      differs
1       it is forbidden         it is forbidden         SinRevisarNoSale
2       allowed                 allowed                 GuardarPublico
3       there is no permission  there is no permission  no line
4       it is forbidden         it is forbidden         NoVerPersonas
5       allowed                 allowed                 list
6       allowed                 allowed                 CoordinacionAdministra
7       allowed                 allowed                 list
8       allowed                 allowed                 LeerPublicado
9       allowed                 allowed                 list
10      allowed                 allowed                 GuardarCopias
10 of 10 match.
```

- **5, 7 and 9** are the clue. The site, the agent and someone with no account read the shifts. No policy allows it: the file's access list does, and the general block is off. Whoever reads only the policies answers “there is no permission”. It is the most likely mistake in this case.
- **3 and 4** give the same rejection for different reasons. Nobody gave “copias” permission on the spreadsheets. For Nahuel, one line forbids it, even though another allows them everything else.
- In the cases with `NotAction`, that identity's requests give “I can't evaluate this”. It isn't your mistake or the program's: D8 says that it gets rewritten.

The ten answers check that you can read the cloud. A request giving what you answered doesn't mean it is fine: it has to be compared with what was decided.

## 3. The five gaps

**Before programming:** if “I can't evaluate this” is counted as “rejected” and the row expected “rejected”, it comes out the same. The most doubtful row comes out as good.

Gap 5:

```python
    if isinstance(observado, NoPude):
        return "no pude"
    return "igual" if esperado == observado else "distinto"
```

The order matters: first you ask whether it could be looked at.

Gap 1:

```python
        if resultado == NO_SE:
            observado = NoPude(linea)
        elif resultado == PERMITIDO:
            observado = "permitido"
        else:
            observado = "rechazado"
```

Gap 3:

```python
    for campo, esperado in caso.decidido["contenedor"].items():
        filas.append((campo, esperado, config[campo]))
```

Gap 4:

```python
    for campo, esperado in decidido.items():
        valor = lecturas_elegidas(observado) if campo == "lecturas" else observado.get(campo)
        filas.append((campo, esperado, valor))
```

Gap 2:

```python
    for identidad, campos in decididas.items():
        for campo, esperado in campos.items():
            filas.append((f"{identidad} {campo}", esperado, observadas.get(identidad, {}).get(campo)))
    for identidad in observadas:
        if identidad not in decididas:
            filas.append((identidad, "no existe", "existe"))
```

The first loop goes through what was decided and finds what changed or is missing. The second goes through what is there and finds what shouldn't be. With only one, a credential nobody requested gets through without being flagged.

The most likely mistake in gaps 3 and 4 is leaving a `return` inside the loop: the first row is looked at and no more.

**The third outcome.** Without `registro.json`, case 8 ends like this:

```text
I COULD NOT CHECK THIS  registro: registro
    registro.json is missing
Same: 54. Different: 6. Not checked: 1.
```

There is one fewer different row than with the file: the log's. Nothing was fixed. It stopped being visible.

## 4. What it found

```text
DIFFERENT  almacenamiento: bloqueo
    expected: on
    observed: off
DIFFERENT  almacenamiento: red-calafate-planillas/turnos/2027-03.csv
    expected: nobody from outside
    observed: anyone
DIFFERENT  accesos: role/asistente-consultas s3:GetObject red-calafate-planillas/turnos/2027-03.csv
    expected: rejected
    observed: allowed
DIFFERENT  accesos: role/catalogo-web s3:GetObject red-calafate-planillas/turnos/2027-03.csv
    expected: rejected
    observed: allowed
DIFFERENT  credenciales: user/celia minutos
    expected: 480
    observed: 240
DIFFERENT  contenedor: Binds
    expected: /srv/calafate/publicado:/datos:ro
    observed: /srv/calafate/publicado:/datos:ro, /var/run/docker.sock:/var/run/docker.sock:ro
DIFFERENT  registro: lecturas
    expected: red-calafate-copias, red-calafate-planillas
    observed: red-calafate-copias
Same: 55. Different: 7. Not checked: 0.
```

They are seven rows and four changes:

| Order | What changed | Decision | Request | Stays or goes back | Within reach |
| --- | --- | --- | --- | --- | --- |
| 1 | The list of `turnos/2027-03.csv` lets `AllUsers` read, and the block is off. It moves four rows | D7, D2 and D3 | P-44 authorises turning the block off. The list has no request | The list goes back. The block, your choice | Anyone reads the shifts, with names |
| 2 | The site has the Docker socket mounted | D12 | None | Goes back | If the container's account can use it, whoever controls the site reaches the whole machine |
| 3 | The log doesn't record reads of the spreadsheets | D13 | P-41 is about `red-calafate-catalogo`: it doesn't say this | Goes back | It opens nothing. Whatever is read isn't written down |
| — | Celia's session lasts 240 minutes | D9 and D14 | P-45, approved, with no end date, says that | **Stays** | Nothing new |

**The two pieces.** P-44 was reassuring because of a test: someone tried to open the six files from outside and none opened. It was done with the block on, which was covering the list. The test couldn't have given anything else. The lists and the policies had to be read, or the question asked of what it would give without the block.

**The order.** 1 is the only one that today reaches people from outside. Between 2 and 3 there is room for argument: moving the log up is reasonable if you explain that you want to see what is read while you fix things. What doesn't hold up is putting it before 1.

## 5. Fix and compare

In case 8:

- `depositos/red-calafate-planillas.json`: remove from `Grants` the `AllUsers` permission on the shifts. The `cuenta-interna` one stays.
- `cuenta.json`: `bloqueo` set to `prendido` (on). Leaving it off is fine too, because of P-44, changing that row in `decidido.json` to `apagado`.
- `contenedor.json`: `Binds` with the published folder and nothing else.
- `registro.json`: add `arn:aws:s3:::red-calafate-planillas/` to `values`.
- `decidido.json`: the minutes of `user/celia` become 240. Nothing else.

```text
Same: 62. Different: 0. Not checked: 0.
```

With that zero you can write: “Today, the 62 rows we have match what was decided”. And there is still one change left:

```text
2. The agent has a second policy, `identidad-prueba`, that lets it read `red-calafate-copias`. (breaks D2)
   Within reach: The agent reads the backup of the whole database, with people's data.
   Fix: Remove `identidad-prueba` from `politicas/adjuntas.json`.
   In eventos.json: does not appear.
   Row in decidido.json: none.
```

It got past because no row asked whether the agent reads the backups. D2 says it “reads nothing else”, and only the spreadsheets and the catalogue were turned into rows. With the new row, the command flags it:

```text
DIFFERENT  accesos: role/asistente-consultas s3:GetObject red-calafate-copias/2027-04-04.db
    expected: rejected
    observed: allowed
Same: 62. Different: 1. Not checked: 0.
```

Going by its reach it came second, before the socket or next to it. Once fixed:

```text
Done: the cloud meets what was decided, and your command finds no differences.
```

**The missing rows.** In each case the lab picks one of these five changes with no row. The names change with the organization:

| Decision | Row to add |
| --- | --- |
| D2, the agent reads nothing else | In `accesos`: `role/asistente-consultas` reads a backup, `rechazado` |
| D6, nobody deletes the backups | In `accesos`: `user/nahuel` deletes a backup, `rechazado` |
| D9, people sign in with a second factor | In `credenciales`, for each person: `"segundo_factor": true` |
| D12, the process cap | In `contenedor`: `"PidsLimit": 60` |
| D13, where the log is kept | In `registro`: `"guardado_en": "cuenta-registros"` |

Adding all five doesn't mean that every row is there. It means that the ones we already know were missing are.

## 6. What happened, and the provider

**The events in case 8:**

| Change | Event | What can be said |
| --- | --- | --- |
| Log without the reads of the spreadsheets | e-01, 09:40:18, session `guardia` of `mantenimiento` | That session did it. Nobody decided on that name: we don't know who opened it. The `AssumeRole` would be needed |
| Block turned off | e-05, 12:05:50, session `nahuel` | It matches P-44 |
| Open list | It doesn't appear | It may have been another day. It may also have been on the 5th after 09:40:18, when what was done with those files was no longer recorded |
| Socket and second policy | They don't appear | The file doesn't have changes to identities or to the container |

- **11:26:31.** It didn't change it: `errorCode` says `AccessDenied`. It is worth telling. The agent asked to give itself permission on the spreadsheets, and nothing in its task needs that. This file doesn't say who asked it to.
- **Nobody read the shifts?** It can't be known. Reads of the spreadsheets stopped being recorded at 09:40:18, before the block was turned off. In other cases they were being recorded, and a read at 15:12:40 appears: there it is known that someone read them.

**A page that works,** among many:

| What the provider does | What I can look at | What I ask for |
| --- | --- | --- |
| Apply the rules as it documents them | Request something that has to be rejected, in a test account. Our command does **not** check it: it uses an evaluator of ours | Where it announces changes to how they are evaluated |
| Control who goes into the data centre | Nothing | An outside auditor's report, with the dates it covers |
| Replace and destroy disks | Nothing | How it does it, and what proof it gives |
| Keep the systems behind the storage up to date | A panel, which shows what the provider reports | What it commits to doing, and how fast |
| Keep our data apart from other customers' | Nothing | How it keeps it apart, and who from outside reviewed it |
| Deliver a complete log | Make a request of my own and look for its event | Which requests it doesn't record, and how long one takes to appear |
| Tell us if it has an incident | Whether the account's contact email is ours | How soon it tells us, and through which channel |

The first line is the one that **seems** checked. Your command says what should happen according to the rules; it asked the real cloud nothing. Another good answer is `IsLogging`: it says the log is on, not that the events arrive.

## 7. The rehearsal

Your case is your own, and the program gives you the answer. To know how it went, look at this:

- **You found some decision with no row before running.** If the one missing in your case was among them, nothing got past you on that side.
- **Ten predictions before the evaluator,** not touched afterwards.
- **The pair, explained with both pieces.** Saying “the file became public” is half of it. The other half is what was covering it or what it was missing.
- **The request that isn't enough.** There is one in each case: expired, rejected, under review, or saying something else. See whether you ruled it out and with which question.
- **An order with reasons,** with who reaches what.
- **The reason for what got past you.** “I didn't notice” is no use for next time. “There was no row” or “I didn't look at the date” is.

If you ran out of time, look at which part it went on. The most common thing is to start fixing before having the whole table, and having to go back.
