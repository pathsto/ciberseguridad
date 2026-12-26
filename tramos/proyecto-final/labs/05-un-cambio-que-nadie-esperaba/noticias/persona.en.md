---
original: a7d7e177211a
---
# The news: the person who had all the keys has left

**Everything here is fictional.** In the case, today is Monday 11 January 2027.

Olga says on the phone:

> Simón got another job, and today was the last day. We parted on good terms, and Simón will answer the phone until Friday. All the passwords were with Simón, and so were the backups. There’s no replacement.

Nobody suspects Simón. The question is a different one: what depends on something known by a person who no longer works there.

## What you have

- What Simón knew is spread out: the `simon` account, `web/secreto.txt`, the passwords of every account (they are stored as plain text in the database), the user on the computer at the premises and the contract with the model provider.
- `conexion.json` also keeps the passwords, so that the tests can sign in. If you change one in the database, change it there too.
- The secret is created automatically when the website opens and doesn’t find it. **Close the website** before changing any of these things.
- `etapa-5/antes/` keeps the earlier passwords and secret: use it to test that they no longer work.
- The system account on the premises doesn’t exist on your computer. What can’t be tested here goes in the decision, with who does it and when.

## What can be done with 8 hours

| Measure | Hours | What it is |
| --- | --- | --- |
| `sacar-cuenta` | 1 | The `simon` account can no longer sign in |
| `secreto` | 1 | Change the secret that signs the sessions. Everybody has to sign in again |
| `claves-del-equipo` | 2 | New passwords for the four people who remain, given in person |
| `claves-de-todos` | 5 | The same, plus those of the six groups and of `gaspar` |
| `relevo-de-copias` | 2 | Someone else makes the daily backup, with written instructions and one trial run |
| `contrato-del-modelo` | 1 | Find out from Simón whose name the contract is in, and move it to Olga |
| `revisar-todo` | 2 | Run everything again and correct the paperwork. **Always included** |

They don’t all fit. A measure of your own counts if you justify its cost in section 2 of `decision.md`, by name.

## What isn’t known

- Whether Simón took a copy of the database home to work on.
- Whose account `gaspar` is. Olga was going to ask Simón.
- Who has a user on the computer at the premises, apart from Simón.
