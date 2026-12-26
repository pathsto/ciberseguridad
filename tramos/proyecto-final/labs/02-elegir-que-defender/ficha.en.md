---
original: 9b2165823385
---
# Phase 2 case sheet: hours, measures and what the team told you

**Everything is fictional:** the people, the hours, the costs and what happened. The costs belong to the exercise and are no use for estimating real work. This sheet is added to `percha/ficha.en.md`, the one from phase 1.

## How much time there is

Olga got **40 hours** of work to defend the systems. It’s a ceiling: you can use fewer. Each measure goes in whole or doesn’t go in.

## The twelve measures

The cost includes making the change, testing it and running normal use. The sheet doesn’t say which problem each one solves or whether you need it: that comes from your scenarios.

| Measure | Group | Hours | What is done |
| --- | --- | --- | --- |
| `prestamo-del-grupo` | Accounts and permissions | 4 | The website shows each loan only to its group and to the team |
| `aceptar-prestamos` | Accounts and permissions | 2 | Only a Loans account can accept a request |
| `carpeta-del-equipo` | Accounts and permissions | 3 | The shared folder no longer opens with group accounts |
| `revisar-cuentas` | Accounts and permissions | 3 | Each account is confirmed with Olga and the ones that shouldn’t be there are closed |
| `busqueda-segura` | Web application | 4 | The search sends the text separately from the database query |
| `texto-escapado` | Web application | 2 | What a group writes is shown as text, not as part of the page |
| `pedidos-propios` | Web application | 5 | The website rejects requests that come from another page |
| `copia-completa` | Database and backups | 5 | The backup also has the last things saved, and one is restored to check it |
| `copia-privada` | Database and backups | 2 | New backups can be read only by the account that makes them; the permission of the old ones is corrected |
| `secreto-nuevo` | Secrets and encryption | 5 | The session secret is changed and kept outside the code and the notes |
| `claves-con-hash` | Secrets and encryption | 8 | The database keeps a salted hash of each password, not the password |
| `reglas-de-red` | Network | 10 | The computer at the premises accepts only the connections it needs. It’s tested on a virtual machine of your own |

A **salted hash** is a value calculated from the password and a random piece of data. It’s used to check the password without storing it.

**Separately, the agent’s limits:** `limites-agente`, **12 hours**, group `agent`. The program that carries out the agent’s requests checks whose each booking is before changing it, and some actions wait for a person. It comes out of the same 40 hours and has to be in your plan. It doesn’t count among the six defences.

You can add a measure of your own if you explain why it costs what you say. Compare it with one in the table that is similar.

## What can’t be allowed

On signing the agreement, Olga drew three lines:

- **A.** That a group is left without costumes on the day of the show.
- **B.** That a person’s contact details or password reach someone who doesn’t need them to coordinate a loan with that person.
- **C.** That one same problem takes more than 40 hours of work in a year.

A scenario is **high** if, with the upper end of your range, it crosses any of the three. **Medium**, if it crosses none but interrupts one of the week’s tasks. **Low**, if it’s a nuisance.

The one who accepts a risk at the association is Olga, who answers for what happens. Simón can say what it would cost and Nadia, how it changes the work.

## What the team told you

These are each person’s memories, not records. They’re for building a range. What nobody knows is here too.

- **Nadia:** between 20 and 30 messages arrive a month. Redoing a wrong booking takes between 1 and 4 hours of phone calls. If it’s discovered in the week of the show, up to 10.
- **Nadia:** the model provider didn’t answer three times in the last year. Once it was two hours and another time, two days. Nadia read the messages by hand and lost between 1 and 6 hours each time.
- **Simón:** the disk at the premises broke once in five years. Entering again what was missing took between 10 and 30 hours, between everyone.
- **Pilar:** last year, two groups asked how another group had got their phone number. Nobody found out. Talking to each one took between 2 and 5 hours.
- **Teo:** on searching for a costume by name and getting an error from the website, Teo goes to the racks. It happens once or twice a month and takes less than half an hour.
- **Olga:** nobody looks at whether someone gets in with another person’s account. Olga doesn’t know whether it has happened.
