---
original: d9bd0a86941d
---
# Solution: the La Percha Andariega report and its defence

Your report can propose the opposite and be right. Compare three things: whether Olga can decide with the first page alone, whether each mark leads to a file that says that and no less, and whether the defence made you look at something again.

This example uses the published solutions of phases 1 to 8, with number 27 and the news about the model. The figures come from those files, and the repository’s automatic test adds them up again. If you’re missing a phase, your report has fewer rows and says so in part 4.

## 1. The two guides

1. Why the work was done, the findings told by what they do to the organization, and recommendations that stop them happening again. Technical details come later, and it asks you to avoid jargon.
2. To understand the problem, repeat it and fix it. For each finding it asks for, among other things, an identifier, a clear title, the effect, a description and the steps to correct it.
3. It’s an opinion, for this reason: the team with its professional titles, the legal disclaimer and a CVSS score are about a consultancy and its client. Here they don’t help decide anything. The scope and the limitations do.
4. Who fixed it. “Simón fixed the permission”, or “I fixed the permission”.
5. A verb turned into a noun, which needs another verb to work. “I restored the backup.”

## 2. What turns up when you gather

- **The plan and what was done don’t match.** `plan.csv` adds up to 39 hours: the agent’s limits, 12, and eight defences, 27. In `etapa-3/pruebas.csv` there are seven. `carpeta-del-equipo`, the 3-hour one for the staff folder, was missing. Nobody decided to leave it out: it got lost between two phases, and it came back as a finding in phase 6, where it was done. And `copia-privada` was only half done: the case sheet also asks for the old backups to be corrected.
- **One reason for waiting doesn’t fully hold.** `etapa-6/decisiones.csv` leaves the passwords until March because “only the account that makes the backups can read them”. That’s true of the new ones. It’s the kind of thing a report finds because it forces you to put everything together.
- **Two findings from different phases touch.** The account `gaspar` appears in phase 1 as a question. In phase 4 you see that it can also approve the agent’s cancellations. The question was worth more than it seemed.
- **15 January is the first date to fall due.** After it come 21, 22 and 29 January, and 31 March.
- **One date has already passed.** `etapa-8/decisiones.csv` said the sign-ins would be reviewed on Monday 30 November, and nothing is noted.

## 3 to 5. The report

This is how `etapa-9/informe.md` ended up, with the correction from the defence already made:

```md
# Security report: La Percha Andariega

13 January 2027, in the case. Everything is fictional. The work was done on a copy, number 27.

## 1. For the coordinator

Olga: you asked me to keep the loans running and to make sure each group could see and change only its own. I worked on a copy of the systems, not on the computer at the office. [A1]

**What works, in the copy.** The ten everyday tasks work. [A2] A group can no longer open another group’s loan or the list with everyone’s phone numbers. [A3] [A4] The agent doesn’t cancel a booking until Loans approves it. [A9]

**What is missing.** The old backups contain the passwords of every account, and nothing shows that they are closed. It was in the plan and I left it half done. [A5] [A6] [A25] I’ll finish it this week, with no new hours.

In the November incident someone used Nadia’s account and cancelled three bookings. All three have been recovered. We don’t know who it was. [A16] [A17]

I need you to decide three things:

| Decision | Cost | Risk that remains |
| --- | --- | --- |
| **1. Have the website make anyone who gets the password wrong several times wait.** In November there were six attempts in a row and then they got in [A16] | 4 new hours: 3 for the change and 1 to test everything again [A29] | Anyone who already knows a password still gets in. Six attempts are few: this might not have stopped them [A30] |
| **2. Close Gaspar’s account,** if it doesn’t belong to anyone on the team | 3 new hours [A6] | Until you answer, whoever has that password sees everyone’s loans and can approve cancellations [A8] [A25] |
| **3. Let the agent keep working,** with today’s limits, and write down now how to manage without it | 2 new hours [A27]. Also Nadia’s time for each approval, which we didn’t measure | It can book a costume nobody needs, and that is only noticed when someone looks [A8] [A14] |

That is 9 new hours. [A6] [A27] [A29]

**I’m not asking you yet** for two things whose cost I don’t know: taking the fixes to the computer at the office, and keeping a backup away from there. I’ll bring you the estimates on 29 January.

**By Friday 15 January** I need to know whose account Gaspar’s is. [A7] The other two decisions can go in the same message.

## 2. What changed and how to repeat it

Simón: each test in this table finds the flaw in the initial version of the case and no longer finds it in my copy. [A3] [A4]

| What used to happen | What happens now | Test |
| --- | --- | --- |
| A group opened another’s loan, with its contact | It gets a 403. The owner and the staff still see it | `test_prestamo_ajeno` [A3] |
| Any account accepted a request | Only Loans | `test_aceptar_solo_prestamos` [A3] |
| An apostrophe broke the search | It is searched for as text | `test_buscar_con_apostrofo` [A3] |
| The note on a request became part of the page | It shows exactly as it was written | `test_nota_es_texto` [A3] |
| The daily backup lost the latest changes, with the website open | It includes them | `test_copia_trae_lo_ultimo` [A3] |
| Any account on the computer could read the backup | Only whoever makes the new backup can read it | `test_copia_privada` [A3] |
| The session secret was in a shared note | The old one no longer opens anything | `test_secreto_viejo_no_sirve` [A3] |
| A group opened the contact list of all six | It can no longer open it | `test_grupo_lee_contactos` [A4] |

The agent has eight limits in the program. [A23] Ten scripts end as they should, five of them with requests that aren’t allowed. [A9]

Since 11 January the agent also understands the way the new version of the model asks for the tools. [A2] It took 7 of the 8 hours there were for that change, apart from the plan’s 40. [A11]

**What my four tests from phase 6 found.** In the copy that was already defended, two flaws. The contact list is now closed: 4 of the 6 hours there were, including the hour to test again. [A28] [A29] The other one is still there: the password read in a backup can be used to sign in as Nadia. In the second round, that test found it again and the other three found nothing. [A4]

**Planned, and done late or by halves.** `carpeta-del-equipo` was in the 39-hour plan and not among the phase 3 defences: it was only done in phase 6. [A5] [A28] `copia-privada` included correcting the permission on the old backups, and nothing shows that this was done. [A5] [A6]

To repeat the tests, from the project folder:

    python3 ../ciberseguridad/tramos/proyecto-final/labs/05-un-cambio-que-nadie-esperaba/todo.py percha

It has to end with 10 out of 10 in normal use, 7 out of 7, 11 out of 11 and 3 out of 3. [A2] The ones from phase 6 are run separately:

    python3 ../ciberseguridad/tramos/proyecto-final/labs/06-probar-con-autorizacion/ronda.py percha

As long as the passwords are written as they are, it has to say `ENCONTRÓ` (found) for `test_clave_leida_en_una_copia` and `nada` (nothing) for the other three. [A4]

## 3. What is still open

| What | Who accepted it | Until when |
| --- | --- | --- |
| The account `gaspar` is still active | Olga | 15 January [A7] |
| The program still understands the old way of asking for tools | Olga | 22 January [A12] |
| The model provider can fail | Olga | 31 March, or the fourth failure of the year [A7] |
| Passwords are written as they are in the database, and one read in a backup gets you in. [A4] Storing them as hashes costs 8 hours [A6] | Olga | 31 March [A7] [A28] |
| “Log out” doesn’t invalidate a copied session. [A22] Fixing it costs 4 hours [A28] | Olga | 31 March [A28] |
| Any account on the computer could read the old backups, and nothing shows that this was corrected [A5] [A25] | Nobody yet | I’ll finish it before 15 January |
| Nothing stops someone who tries many passwords: it stays in the log and isn’t cut off by itself [A18] | Nobody yet | It’s decision 1 |
| The backup is on the same disk as the database [A20] | Nobody yet | Estimate due 29 January |
| The fixes are in my copy and not at the office [A1] | Nobody yet | Estimate due 29 January |

If the database is damaged, work resumes from the previous night’s backup; if the disk breaks, both are lost. [A19] [A20]

On 30 November the sign-ins had to be reviewed, in case someone was trying passwords again. There is no note of whether it was done. [A18]

## 4. What was not tested

- **Anything, at the office.** All the tests are on a copy with invented data. [A1]
- **A real model.** The requests were written beforehand: the tests show what the program stops, not how often the model would ask correctly. [A8]
- **The website under its own system account.** The configuration is written and it needs a virtual machine. [A21]
- **Two of the three monitoring rules, in the system.** R1 and R3 were measured with invented logs. [A14]
- **The other texts on the website.** The tests look at the search and at the note on a request. [A26]
- **The permissions of the old backups.** `test_copia_privada` makes a new backup and looks at that one. [A3]
- **What the four tests from phase 6 left out.** Other ways of getting to the contacts, another account reading a backup, loans already handed over and a request sent from another page. [A4]
- **The model’s new way of asking, after the last fix.** The last saved run has the totals of three phases, and the one for phase 5 is from before. [A2]

## 5. The agent

**It should keep working until 29 January, and then it’s decided again.** The first week of the new version ends that day, and Nadia will have looked at the notices. [A12]

**Within these limits.** Each run handles a single message and works only for the group that sent it. It doesn’t book a costume that’s taken, it notifies only that group’s email and it doesn’t choose the text of the notice. A cancellation waits for Loans. [A10] [A23]

**What the limits don’t see.** A group can ask for every costume, one by one. Someone else’s order about a group’s own loan passes every limit: only Nadia can notice it. [A8]

**It is stopped if one of these three things happens:**

1. After a change, a script or the approvals don’t end well. [A2]
2. In `base.csv` there is a cancellation by the agent without an `aprobar` with the same trace. [A10]
3. R1 warns that the agent and the database don’t match, and nobody explains it within the day. [A15]

**Who and how.** Olga decides, and Simón stops running it. [A15] In my copy that is enough; Simón has to tell me how it starts at the office. Nadia answers the messages by hand. She already read them that way when the provider failed, and how to answer them isn’t written down yet. [A6] [A12] That’s why decision 3 includes writing it down and testing it.

## 6. How to maintain it

- **After each change,** run the tests, with the two commands above.
- **Each alert from the rules** has a card with who looks at it and what they do first. [A15] The cap is 2 alerts a day. [A24]
- **How far to trust them.** In two invented weeks, 12 of 14 alerts were true, and the rules saw 12 of 15 problems. They don’t see what goes slowly. [A13]
- **The daily backup** can be read only by the account that makes it. If Simón is away, nobody else can: someone has to decide who stands in. [A20]
- **If a backup is restored,** everything is run again afterwards. In the test all 7 tables matched. [A19]
- **Dates:** on 21 January the provider withdraws the old version of the model. On the 22nd the old way comes out of the program. [A12]

## 7. References

| Mark | File or test | What it shows |
| --- | --- | --- |
| A1 | etapa-1/acuerdo.md | The purpose, and that the scope is a copy with invented data and not the office |
| A2 | etapa-6/todo.txt; etapa-5/despues.txt | After the last fix: normal use, 10 out of 10; phase 3, 7 out of 7; phase 4, 11 out of 11. On 11 January, before that fix, phase 5 too, 3 out of 3, with the model’s new way of asking |
| A3 | etapa-3/pruebas.csv; etapa-3/pruebas.py | The seven tests, with what they gave before and after |
| A4 | etapa-6/pruebas.csv; etapa-6/pruebas.py | The four tests: what each one found in the initial version, in the defended one and in the second round, and what it doesn’t show |
| A5 | etapa-2/plan.csv; etapa-3/pruebas.csv; etapa-3/pruebas.py | 39 hours in the plan. `carpeta-del-equipo`, 3 hours, isn’t among the seven defences. The test for `copia-privada` looks only at the new backup |
| A6 | etapa-2/ficha.md | `revisar-cuentas`, 3 hours; `claves-con-hash`, 8; that `copia-privada` includes correcting the permission on the old ones; and that Nadia read the messages by hand when the provider failed |
| A7 | etapa-2/decisiones.csv | Who accepted each risk and until which day |
| A8 | etapa-4/explicacion.md | What the scripts show and what is left uncovered: there’s no cap on bookings, someone else’s order about a group’s own loan passes, and `gaspar` can approve |
| A9 | etapa-4/resultados.csv | The ten scripts, without limits and with them. The group’s own cancellation goes through after Nadia approves |
| A10 | etapa-4/herramientas.csv; percha/agente/pendientes.py | What each tool does on whose behalf, and that approving leaves a line with the same trace |
| A11 | etapa-5/horas.csv; etapa-5/noticia.md | 4, 1 and 2 hours, of the 8 there were for the news |
| A12 | etapa-5/decision.md | The dates of 21 and 22 January; that Nadia looks at the notices until the 29th, and that how to answer without the agent is still to be decided |
| A13 | etapa-7/medicion.md | 14 alerts, 12 true; 15 problems, 12 seen. The two slow ones are among those that got past |
| A14 | etapa-7/cobertura.csv | Which sources each rule looks at, whether it was tested in the system and what it wouldn’t see |
| A15 | etapa-7/fichas.md | Who looks at each alert and what they do. Switching off the agent is Olga’s decision |
| A16 | etapa-8/linea.csv; etapa-8/explicaciones.csv | Six wrong passwords in a row, a sign-in and three cancellations with the account `nadia`, from an address that isn’t hers. Who it was is left undecided |
| A17 | etapa-8/recuperacion.csv; etapa-8/comparacion.txt | Which state loans 11, 12 and 19 go back to, and that everything affected was recovered |
| A18 | etapa-8/decisiones.csv | That nothing else was blocked, and the review on 30 November |
| A19 | etapa-3/restauracion.txt | A backup restored into an empty folder: all 7 tables match |
| A20 | etapa-3/decisiones/copias.md | A single account can read the backup, and it’s still on the same disk as the database |
| A21 | etapa-3/sin-comprobar.csv | The configuration that was written and the test that’s missing |
| A22 | etapa-3/decisiones/secreto.md | The new secret doesn’t solve “Log out” leaving a copied session alive |
| A23 | percha/agente/limites.py | The eight limits: one message per run, only the group that sent it, the costume free, one notice to its email with the program’s text, and the wait |
| A24 | etapa-7/tope.json | Two alerts a day, and why |
| A25 | etapa-1/accesos.csv; etapa-2/escenarios.csv | `gaspar` gets in, and its role is the Loans one, which sees everyone’s loans. The backups were left readable by any account on the computer and carry the passwords as they are |
| A26 | etapa-3/decisiones/web.md | The two tests look at those two places |
| A27 | etapa-5/noticia.md | `sin-agente`, 2 hours: write down how Nadia answers and test it with two messages |
| A28 | etapa-6/decisiones.csv | `carpeta-del-equipo`, 3 hours, and testing again, 1, done. Olga postponed the passwords, 8, and “Log out”, 4, until 31 March |
| A29 | etapa-6/ficha.md | The 6 hours there were; `tope-de-intentos`, the cap on attempts, 3; and `volver-a-probar`, testing again, 1, which goes with any fix |
| A30 | etapa-8/aviso.md | It isn’t known how they got the password: six attempts are few to guess one at random |
```

**Look at five decisions in this report:**

- **The first page tells what was left half done.** “It was in the plan and I left it half done” is hard to write. Leaving it out wouldn’t have been lying about a test: it would have been letting Olga believe something else.
- **The decision about the agent comes with its brake and its replacement.** Writing what would happen if it were stopped showed that nobody had written down how to work without it. That’s why decision 3 costs 2 hours and not zero.
- **Decision 1 comes from the incident.** In November they tried passwords on the website, and storing them as hashes doesn’t stop that: it protects if someone takes the database. It’s also defensible to ask Olga to bring those 8 hours forward, because of what phase 6 found.
- **Not everything open is a decision for today.** Taking the fixes to the office matters a lot, and asking for it without knowing the cost is no use to Olga. It’s stated on the same page, with a date. It’s also defensible to make it one of the three, with an estimate of yours marked as such.
- **Part 4 starts with the office.** It’s the easiest thing to forget: almost everything else in the report is true in a copy.

The checker, on the report alone:

```text
bien  el informe tiene sus siete partes
bien  la primera página trae tres decisiones con su costo y su riesgo
bien  cada marca lleva a algo que existe en tu proyecto
mirá   parte 1, ¿es una afirmación? No tiene marca: «**I’m not asking you yet** for two things whose cost I don’t know: tak»
bien  el informe no trae claves

Las piezas encajan. Falta lo que un programa no ve: seguí con la práctica.
```

The `mirá` came up because of the date, the 29th. That paragraph announces what is still to be estimated and claims nothing a file would have to show: it stays without a mark. The lines that start with `bien` say that the report has its seven parts, that the first page has its three decisions, that each mark leads to something in the project and that there are no passwords.

## 6 and 7. The defence and the correction

Without an agent, with draw 27. The first question comes out like this:

```text
Sorteo 27.
Pregunta 1 de 8 (la 8 de la lista). Tipo: assumption

Suppose the groups go from six to sixty. Which limit, rule or task stops being enough first?

Contestá sin mirar y anotala en la fila 1 de defensa.csv.
```

The last line asks you to answer without looking and note it in row 1. The strongest decision in this report is number 3, letting the agent go on. `etapa-9/defensa.csv`:

```csv
n,tipo,pregunta,respuesta,evidencia,premisa,resultado
1,assumption,What stops being enough first with sixty groups?,"Nadia. She approves each cancellation by hand and has one hour a day for alerts","etapa-2/ficha.md: today between 20 and 30 messages a month arrive. etapa-7/tope.json: the hour a day is for the alerts, not for approving. How many messages are cancellations hasn’t been counted",It takes for granted that ten times more groups bring ten times more work. That may not be so,stands
2,assumption,"With half the hours, what comes out first and who is left most exposed?","I keep the agent’s limits, the loans, the folder and the backup. The website work comes out","etapa-2/plan.csv: 12, 4 and 3 are 19, and with the backup it’s 24. The backup doesn’t fit in 20. The groups are left most exposed, if the disk breaks. My answer added up wrong; the report doesn’t mention this",-,stands
3,strongest decision,"If your strongest decision goes wrong, who finds out first?","A group, when it goes to pick up a costume the agent booked for another that didn’t need it. Weeks may go by","etapa-7/cobertura.csv: R1 wouldn’t see harm that the agent and the database tell the same way. etapa-4/explicacion.md: there’s no cap on bookings",-,stands
4,assumption,"If the computer at the office doesn’t turn on tomorrow, what gets recovered?",Everything up to the night before: I restored a backup and it matched,"etapa-3/restauracion.txt: it matched, on the same computer. etapa-3/decisiones/copias.md: the backup is still on the same disk as the database. If it’s the disk that fails, nothing comes back",The question doesn’t say what broke. If the disk is healthy it can be read in another machine,corrected
5,evidence,Which file does your most important figure come from and what doesn’t it say?,The ten tasks. It comes from the last run and says nothing about what is forbidden,"etapa-6/todo.txt: 10 out of 10. None of the ten tries something it shouldn’t: the tests in etapa-3/pruebas.py and etapa-6/pruebas.py look at that",-,stands
6,evidence,What is the worst that can happen before the next date and who accepted it?,"That someone gets in with Gaspar’s account and approves a cancellation. Olga accepted it, until the 15th","etapa-2/decisiones.csv: E10 is postponed until 15 January, in Olga’s name. etapa-4/explicacion.md: gaspar can approve. When Olga accepted it, that last part wasn’t known: it’s in decision 2",It takes for granted that someone accepted everything that’s open. Four rows in part 3 say otherwise,stands
7,assumption,"If the model asks wrongly one time in ten, what harm can it still do?","Book too much, for the group that wrote. Not cancel, because that waits","etapa-4/explicacion.md: a cap on bookings is missing. etapa-4/resultados.csv: the five requests that weren’t allowed achieved nothing outside their group",One in ten is a number from the question: nobody measured it,stands
8,strongest decision,What is the best argument for stopping the agent and what do you answer?,"That nobody has seen the new version choose and that Nadia has already read the messages by hand. I don’t know how long it would take her to do it always","It has to be measured: have Nadia answer two messages by hand, with the procedure from decision 3, and note how long each one takes",-,I don't know
```

Three rows to look at:

- **Row 2 is answered wrongly and the report doesn’t change.** The sum done from memory didn’t work out. It stays written as it came, with the right sum next to it.
- **Row 4 corrected the report.** What was tested was true. The sentence in the report said more: it was about the computer, and the test had been on the same computer.
- **Row 8 ends in “I don’t know”**, and that’s fine: it says which information is missing and how to get it. It’s also the question that weighs most on 29 January.

`etapa-9/correccion.md`:

```md
# The correction

## 1. The question

Number 4: if the computer at the office doesn’t turn on tomorrow, what gets recovered?

## 2. The change

Before: If the computer breaks, work resumes from the previous night’s backup.

Now: If the database is damaged, work resumes from the previous night’s backup; if the disk breaks, both are lost.

## 3. The evidence

etapa-3/decisiones/copias.md, part 3: the backup is still on the same disk as the database. The restore in etapa-3/restauracion.txt was done on that same computer. I also changed the first page, which now mentions keeping a backup away from the office, and added a row in part 3.
```

The whole checker:

```text
bien  el informe tiene sus siete partes
bien  la primera página trae tres decisiones con su costo y su riesgo
bien  cada marca lleva a algo que existe en tu proyecto
mirá   parte 1, ¿es una afirmación? No tiene marca: «**I’m not asking you yet** for two things whose cost I don’t know: tak»
bien  el informe no trae claves
bien  las ocho respuestas citan evidencia o dicen cómo se averiguaría
bien  la corrección está en el informe, o dice por qué no hizo falta

Las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

The two new lines say that the eight answers cite evidence or say how to find out, and that the correction is in the report.

**If you did it with your agent,** the questions will be more about your report, and they may also bring something false. An invented example: “If the agent deletes the messages it reads, how do you investigate a complaint?” The agent doesn’t delete messages: it marks them as read, and you can see that in the table `mensajes` in the database. That goes in `premisa`. Then you answer what’s left of the question, which is a good one: the text is still in the database.

**If you didn’t correct anything,** that’s fine if the hardest question really is hard. One sign that you chose an easy one: you answered it without hesitating and the file says the same thing, word for word.

**It shows:** that those eight questions have an answer or have a way to one. **It doesn’t show:** that the report is right. Another eight questions may find something else.

## 8. If you decided to stop the agent

That’s a good answer too. It’s supported like this: nobody has seen the new version of the model choose, there are between 20 and 30 messages a month and Nadia has already read them by hand. The cost is the 2 hours to write down and test how to manage without it, plus Nadia’s hours, which haven’t been measured. The risk that remains is that a message waits too long. What would change your mind has to be something people can see: for example, a week with the new model in which someone compares each request from the agent with what Nadia would have done.

What you can’t support is stopping it “because agents are dangerous”, or leaving it “because the tests pass”: the tests use requests written beforehand.

## 9. The three messages

**Olga: no.** **Answer:** “Not yet. What I fixed was tested in a copy, and I changed and tested nothing at the office. Once those fixes are at the office and tested there, you can tell them what changed, not that they can stop worrying.” It’s supported by parts 1, 3 and 4: there are risks she herself accepted until March. **In the report:** if she read it and understood “safe”, the page wasn’t that clear. It would be better to put what’s missing before what works.

**Simón: first, see whether it happened.** **Answer:** “The report doesn’t say that. Where did it get the three cancellations from? Before switching it off, look in this week’s logs for each cancellation by the agent and its approval.” What his assistant said is a claim without a source. It may be mixing in the three from the November incident, which were made with Nadia’s account and not by the agent. You check it in `base.csv` and `agente.jsonl` at the office. If there is a single cancellation without approval, the brake in part 5 applies and Olga is told right away. **In the report:** nothing, if none turns up. Perhaps a sentence that separates the incident from the agent more clearly.

**Pilar: not like that.** **Answer:** “I can’t sign it: nothing was tested at the office, and in the copy the passwords are still written as they are. I can sign this: ‘In a copy of its systems, the association checked eight defences with a test for each one, and it has a plan with dates for what is missing’.” No file supports “protected” or “everything”. The new sentence is supported by the seven rows of `etapa-3/pruebas.csv`, the one for the folder in `etapa-6/pruebas.csv` and the dates in part 3. **In the report:** nothing. If Pilar is going to ask for this often, it helps to add a paragraph that can be quoted.
