---
original: 1fcb9da2da05
---
# Solution: choose what to defend first

There is more than one good plan. Compare three things: whether each defence answers a scenario, whether what was left out has someone who accepts it and until when, and whether you can say which fact would make you change.

The outputs are from the lab’s programs with these same files, and the repository’s automatic test compares them. They are in Spanish. The copy is the one for number 27.

## 1. The two guides

1. The four questions are what we are working on, what can go wrong, what we are going to do about it and whether it was enough. You already answered the first in phase 1, with the inventory and the diagram.
2. Reduce, eliminate, transfer and accept. Transferring doesn’t by itself lower the likelihood or the damage: the guide asks you to write down who is left in charge of what remains.
3. Whether the chosen measures can be tested, and whether you can measure that they worked.
4. The current profile says which outcomes the organization achieves today and to what extent. The target one, which it chose and in what order.
5. Comparing the two profiles, seeing what is missing and building an action plan with priorities. Your access table is a part of the current profile.

## 3. The scenarios

There are ten, so that you can compare. Six are enough.

```csv
id,condicion,causa,que_pasa,a_quien,evidencia,veces_min,veces_max,horas_min,horas_max,supuesto,nivel
E1,outside-text,The agent cancels whichever booking it is told to and doesn’t check which group the message is from,One group’s message gets another group’s booking cancelled,The group left without costumes,accesos.csv: the agent cancels any group’s booking,"0,5",6,1,10,That at most 6 messages a year carry someone else’s loan number; nobody counted them,high
E2,mistake,The backup is made with the website open and takes a single file,The disk breaks and the backup doesn’t have the last things entered,The groups with bookings from those days,copias/copiar.py: it copies base.db and nothing else,"0,1","0,5",10,30,That the disk lasts as it has so far: one breakdown in five years,high
E3,supplier,The agent depends on an outside company,The provider doesn’t answer and the messages go unread,Nadia; and the group waiting for an answer,ficha.en.md: The systems,2,6,1,6,That next year it fails about as often as this one,medium
E4,people,The website doesn’t check whose a loan is and the shared folder opens with any account,One group sees another’s email and phone number,The six contact people,pruebas.txt: hugo /prestamos/1 and hugo /archivos/contactos.csv,2,10,2,5,That it happens at most 10 times a year; there are two questions and no record,high
E5,people,The secret that signs the sessions is in a note in the shared folder,Someone builds another account’s session and gets in without its password,Everyone with an account,archivos/como-arrancar.txt: item 2,0,1,8,30,That someone uses that secret at most once a year; it isn’t known who read the note,high
E6,-,Accepting a request doesn’t require being from Loans,A group accepts its own request and the store prepares something Nadia didn’t review,Nadia and Teo,accesos.csv: hugo accepts request 9,1,6,1,3,That at most 6 times a year a group accepts its own request; nobody counted them,medium
E7,-,The search puts what is typed inside the database query,An apostrophe breaks it; a text built for that purpose could read other tables,Teo almost always; every account in the worst case,web/rutas.py: ver_prendas,12,24,"0,2","0,5",That nobody uses it on purpose; if it happens the harm isn’t measured in hours,high
E8,-,A request’s note is shown as part of the page,What a group wrote runs in Nadia’s browser and uses Nadia’s permissions,Nadia and the other groups,web/paginas.py: pedidos shows the note unchanged,0,1,4,20,That nobody writes code in a note more than once a year,high
E9,people,The backups are left readable by any account on the computer and carry the passwords as they are,Whoever uses that computer takes the contacts and the passwords,Everyone with an account,copias/copiar.py: chmod,0,"0,5",8,30,That only Simón gets into the computer at the premises; Simón still has to be asked how many accounts it has,high
E10,people,There is an account with the Loans role that isn’t on the case sheet,Someone who is no longer there gets in and sees everyone’s loans,The six groups,pruebas.txt: gaspar /archivos,0,1,2,8,That the account belongs to someone who left; nobody has asked yet,high
```

**Look at three decisions.** E7 is a nuisance of minutes, and is still high: the worst case decides it, because it crosses line B. E3 can take more hours a year than E5, and is medium: Nadia absorbs that work and it crosses no line. In E10, “someone who is no longer there” is the assumption, not a fact: that’s why it appears in its column.

## 4. The ranges

```sh
python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2
```

```text
Horas de trabajo por año, según tus rangos:
 1. E1    de 0,5 a 60
 2. E4    de 4 a 50
 3. E3    de 2 a 36
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8
```

**What it shows:** the order by the upper end. **What it doesn’t:** that E1 is going to cost more than E4. Their ranges overlap almost entirely. Nor does it show the harm to someone who sees their phone number passed around.

## 5. The law

With Uruguay, the country in the phase 1 solution. Consulted on 26 December 2026, in Spanish:

- [Ley 18.331](https://www.impo.com.uy/bases/leyes/18331-2008), the data protection law, article 10. It asks for measures for the security and confidentiality of personal data, and names alteration, loss and unauthorised consultation.
- [Decreto 64/020](https://www.impo.com.uy/bases/decretos/64-2020), its regulation, articles 3 and 4. If an incident with personal data is confirmed, work to reduce its effect has to begin within the first 24 hours. A breach that affects data protection is communicated to the supervisory authority within 72 hours at most of its becoming known. The people significantly affected are also told.

**What changes.** By the upper end of the hours, E3 comes before E5, E2 and E9. But E5 and E9 leave personal data within reach of someone who shouldn’t have it, and E2 loses it. Article 10 asks for measures for both things. That’s why the three go up and E3 goes down. It’s our own reading, made for the exercise: it doesn’t replace that of someone who practises law there.

## 6. The plan

```csv
medida,grupo,horas,responde,prueba
limites-agente,agent,12,E1,With message 1 the agent asks to cancel booking 8 which is another group’s; today it ends up cancelled
prestamo-del-grupo,accounts and permissions,4,E4,Hugo opens /prestamos/1 which is another group’s; today it answers 200 with Vera’s contact details
carpeta-del-equipo,accounts and permissions,3,E4,Hugo opens /archivos/contactos.csv; today it answers 200
secreto-nuevo,secrets and encryption,5,E5,Lola signs a session as Olga with the secret in the note and opens /informe; today it answers 200
copia-completa,database and backups,5,E2,With the website open Lola enters a request and Simón makes the backup; today the backup doesn’t have that request
copia-privada,database and backups,2,E9,Simón makes a backup and another account on the computer opens it; today it can be read
busqueda-segura,web application,4,E7,Nadia searches for d'Artagnan; today it answers 500 and doesn’t find the cape
texto-escapado,web application,2,E8,Lola enters a request with <b>hola</b> in the note; today Nadia sees it in bold and not as Lola wrote it
aceptar-prestamos,accounts and permissions,2,E6,Hugo sends the acceptance of request 9; today it ends up accepted
```

It’s 39 hours: eight defences from four groups and the agent’s limits. It doesn’t use the network.

```csv
escenario,decision,quien,hasta,por_que
E1,do,-,-,It crosses line A and has the widest range
E2,do,-,-,It crosses line A; the backups are the only thing that lets you go back
E3,accept,Olga,31 March 2027 or the fourth failure of the year,Nadia can read the messages by hand and it crosses no line
E4,do,-,-,It crosses line B and there have already been two questions
E5,do,-,-,It crosses line B; the secret has already been seen and has to be changed
E6,do,-,-,It’s medium and costs 2 hours that were left
E7,do,-,-,The worst case crosses line B and it’s also a nuisance every month
E8,do,-,-,It crosses line B with Nadia’s permissions
E9,do,Olga,31 March 2027,It closes who reads the backups; until that date Olga accepts that the passwords are still written as they are
E10,postpone,Olga,15 January 2027,First Olga has to be asked whose account it is; closing it blindly may cut something off
```

**Why E10, which is high, waits.** Asking uses no hours of the plan and has to be done first. If Olga answers that the account shouldn’t be there, `revisar-cuentas` costs 3 hours and there is one left: `texto-escapado` or `aceptar-prestamos` goes out, and you decide again. Leaving it without a date would be a flaw.

**What stays out:** `claves-con-hash`, `pedidos-propios`, `reglas-de-red` and `revisar-cuentas`. Only a part of E9 is corrected. The passwords are still in view for whoever opens `base.db`, and Olga accepts that too.

```md
# What to defend first

## 1. If nothing is done

The ten scenarios are still possible. According to my ranges, the one that can take most hours is E1, up to 60 a year. The six groups’ contact details are left in view of any account, and if the disk breaks I don’t know how much comes back. What is saved is 39 hours of work, once, and the risk of cutting off a task with a change. I don’t add up the ten ranges: they’re estimates, and several scenarios can come from the same event.

## 2. One assumption changed

E3 assumes that the provider will fail between 2 and 6 times a year. If it failed between 6 and 12, it would go from 2 to 36 hours to 6 to 72: from third position to first. It would cross line C, it would be high and accepting it would no longer be enough. The measure in part 4 would be needed instead of aceptar-prestamos.

## 3. The law

Uruguay. Ley 18.331, article 10: https://www.impo.com.uy/bases/leyes/18331-2008. Decreto 64/020, articles 3 and 4: https://www.impo.com.uy/bases/decretos/64-2020. Consulted on 26 December 2026. They ask for measures against the loss and unauthorised consultation of personal data, and for a breach to be notified within 72 hours at most. That’s why E5, E2 and E9 come before E3, even though E3 can take more hours. It’s my reading: it doesn’t replace that of someone who practises law there.

## 4. Measures I added

None in this plan. If the assumption in part 2 changes: guardia-de-mensajes, 3 hours. It’s writing down how messages are read without the agent and who stands in for Nadia, and trying it out one afternoon. It’s like revisar-cuentas, which is also talking and writing things down.
```

## 7. A changed assumption

```sh
python3 ../ciberseguridad/tramos/proyecto-final/labs/02-elegir-que-defender/ordenar.py etapa-2 --cambiar E3 veces 6 12
```

```text
Horas de trabajo por año, según tus rangos:
 1. E1    de 0,5 a 60
 2. E4    de 4 a 50
 3. E3    de 2 a 36
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8

Si en E3 las veces fueran de 6 a 12:
 1. E3    de 6 a 72
 2. E1    de 0,5 a 60
 3. E4    de 4 a 50
 4. E5    de 0 a 30
 5. E8    de 0 a 20
 6. E6    de 1 a 18
 7. E2    de 1 a 15
 8. E9    de 0 a 15
 9. E7    de 2,4 a 12
10. E10   de 0 a 8

E3 pasa del puesto 3 al 1.
```

The last line says that E3 goes from position 3 to position 1. The new plan takes out `aceptar-prestamos`, 2 hours, and adds `guardia-de-mensajes`, 3: exactly 40. E6 becomes postponed. There are seven defences from four groups, because the message cover isn’t in any of the five.

The checker, with the files from the first plan. It says: 39 of 40 hours, 8 defences from 4 groups and the agent’s limits; the pieces fit together, and what a program can’t see is left for the list:

```text
Tu plan: 39 de 40 horas, 8 defensas de 4 grupos y los límites del agente.
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

## Other plans that also fit

With the costs on the case sheet there are 589 combinations of six defences or more, from four groups, that fit together with the agent’s limits. In 418 the network isn’t there. The automatic test counts them. That they fit in the hours doesn’t mean they are all good: you have to look at which scenario each one leaves unanswered. Two that can be defended:

| Plan | Hours | What it gains | What Olga has to accept |
| --- | --- | --- | --- |
| Limits, `prestamo-del-grupo`, `carpeta-del-equipo`, `revisar-cuentas`, `texto-escapado`, `copia-completa`, `copia-privada` and `claves-con-hash` | 39 | The passwords are no longer in view in the database and in new backups | The session secret has already been seen and still works. The search and who accepts a request stay as they are |
| Limits, `prestamo-del-grupo`, `aceptar-prestamos`, `carpeta-del-equipo`, `texto-escapado`, `copia-completa`, `copia-privada` and `reglas-de-red` | 40 | The computer at the premises stops accepting any connection | The secret, the search and the passwords in view. There’s no margin left, and the network needs a virtual machine |

## 8. Three messages on a Friday

With the numbers of the reference plan. With yours the sums change, not the reasoning.

**Simón: Simón’s word isn’t enough.** The one who accepts is Olga, and Simón can explain the cost to Olga. Nor does it go in without a date. **Answer:** “I’ll write down what you say about the passwords and take it to Olga with the cost and a date to look at it again. Until Olga answers, the row stays undecided”. **I’d change it if** Olga had left that decision to Simón in writing.

**Pilar: the new fact moves an assumption.** E4’s range went from 2 to 10 times a year, with two known cases in a whole year. Now there are two in one month. If it carried on at that pace it would be 24 a year: at up to 5 hours each time, 120. Whether it will carry on isn’t known, and the upper end can no longer be 10. E4 goes from second position to first. In the reference plan it was already in, so the order changes: `prestamo-del-grupo` and `carpeta-del-equipo` are done before the rest. **Answer:** “It becomes the first thing I do. Write down the date, who asked and which detail the other group had, and tell Olga today: there may be an obligation to give notice, with a deadline”. **I’d change it if** the groups had given each other their phone numbers for a joint show: then it didn’t come out of the systems.

**Olga: eight fewer hours.** There are 32 left. You don’t shrink each measure a little: you take one out whole and say what stays open. The measures that answer E2, E4, E5, E7, E8 and E9 add up to 25 hours and, not counting the agent’s limits, there are 20. **Some high scenario stays open with any plan**, and that’s what Olga has to be told. One way out is to drop `copia-completa` and `busqueda-segura`: that leaves 30 hours, six defences and four groups. E2 and E7 become postponed, with Olga’s name and a near date. **Answer:** “It fits, but the backup still doesn’t have the latest data and the search stays as it is. Do you accept that until the end of January, or can we find three more hours for the backup?”. Another way out leaves E4 open and saves the backup; after Pilar’s message it’s harder to defend. **I’d change it if** someone found another disk for the backups or if the one at the premises started to fail: E2 would go first.
