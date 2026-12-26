---
original: 5372565e9302
---
# A reference answer

The numbers and the crossings-out have to match. Your words and your decisions may be different.

## 1. What the guide says

1. Other suppliers not offering an equivalent service; the way it’s built relying on doing things a certain way; the organisation lacking the knowledge to build it differently.
2. What may be worth it: serverless, because the supplier takes care of tasks such as installing patches, or a complex ready-made model, because it saves building and training it. One is enough. An obscure file store, chosen for a handy feature, is to be avoided if it doesn’t use common standards: it’s hard to move and doesn’t give much more than others.
3. They re-estimate what switching would cost, by rebuilding or testing important parts with another supplier.
4. The cost and the time of leaving.

## 2. The map

| Service | Supplier | What for | Format | Time needed to leave | Relies on |
| --- | --- | --- | --- | --- | --- |
| Domain | P | For the school to be found | No data: a transfer code | Up to 10 days | nobody else |
| Email | Q | Messages and codes to sign in | MBOX | 30 days | domain |
| Single account | Q | Signing in to several programs | CSV, without passwords | 30 days | email |
| Files | T | Sheet music and recordings | The original | 30 days | nobody else |
| Website | S | Showing the school | One PDF per page | Same day | domain and T |
| Enrolments | R | Who studies what and how much they pay | JSON | 60 days | single account and T |
| Billing | U | Collecting the fees | CSV | 90 days | enrolments |
| Backups | V | Recovering the files | Only V opens it | 30 days | T |

That’s 8 arrows: email, 1; single account, 1; website, 2; enrolments, 2; billing, 1; backups, 1. If you gave the backups two, to Files and to T, that’s 9 and the crossings-out come out the same: both go to the same supplier.

## 3. Cross out one at a time

| Supplier | What stops | How many |
| --- | --- | --- |
| P | domain, email, single account, website, enrolments, billing | **6** |
| T | files, website, enrolments, billing, backups | 5 |
| Q | email, single account, enrolments, billing | 4 |
| R | enrolments, billing | 2 |
| S | website | 1 |
| U | billing | 1 |
| V | backups | 1 |

2. P, the one for the domain. Only the files and their backups are left.
3. The single account, the enrolments and the billing. Without the domain the email doesn’t arrive, without email the code doesn’t arrive, without the code you can’t get into Enrolments, and without the list there’s no billing.
4. At T too. The original and the backup are in the same place, even though two suppliers are paid. If T loses everything, both can be lost.
5. For example: “If T loses the files, we’ll recover them with V”. The daily backup exists, but it doesn’t protect against that.

One possible choice:

| Dependency | What it gives me | If it fails for a week | How hard it is to leave | Decision | What would make me review it |
| --- | --- | --- | --- | --- | --- |
| Email → domain | An address of my own, which stays the same if I change email supplier | 6 services stop | Easy: a code and up to 10 days | Accept, and note who renews it and when it expires | P raising the price or delaying a transfer |
| Backups → T | A daily backup | There are no backups. If T loses everything, no original either | Medium: the format is V’s, but I have the files and can copy them again | Change: a backup outside T | V starting to store it somewhere else |
| Website → S | A page I don’t have to maintain | People don’t see it | Hard: a PDF can’t be edited again as a page | Accept, and keep the texts and photos separately | Having to rebuild it or the price going up |

Other decisions are valid if each row says what you’d lose and what would make you review it. If you accepted the backups one, your row has to admit that a loss at T can take the backup with it.

## 4. The price rise

| Month | Staying | Leaving | Staying minus leaving |
| --- | --- | --- | --- |
| 1 | 700 | 4150 | −3450 |
| 12 | 8400 | 10,200 | −1800 |
| 23 | 16,100 | 16,250 | −150 |
| 24 | 16,800 | 16,800 | 0 |
| 25 | 17,500 | 17,350 | 150 |
| 36 | 25,200 | 23,400 | 1800 |

1. They tie in **month 24** and it’s worth leaving **from month 25**. With the division: 700 minus 550 is 150 per month, and 3600 divided by 150 is 24.
2. The 500 is no longer on offer. Staying is going to cost 700, so leaving saves 150 per month, and the 3600 is recovered in 24 months.
3. No. The 1200 was paid and won’t come back, whatever it chooses.
4. At 12 months it’s best to stay: it costs 1800 less. At 36 it’s best to leave: it costs 1800 less.
5. **650.** Spread over 36 months, the 3600 is 100 per month: 550 plus 100. Check: 650 × 36 = 23,400, the same as leaving. For less than that, it’s best to stay. To use it in a negotiation, you have to be able to leave for real.
6. Staying. Leaving now costs 6100, and 6100 divided by 150 is 40.7: it’s only worth it from month 41. At 36 months, leaving adds up to 25,900 against 25,200.

One possible sentence: “It’s worth leaving if the school is going to use the service for more than 24 months and moving costs 3600”. The number we know least about is the one for moving the data, 2500: it’s an estimate, and that’s what the second half is for.

## 5. Rehearse the exit

These outputs come from running the lab on macOS, with Python 3.

1. `numero`, `persona`, `taller`, `alta`, `cuota`, `correo` and `estado`.
2. The names in the header come from the first enrolment. If another one lacked a piece of data, its place would be left empty.
3. **201 lines:** 200 enrolments and the header.

   ```text
   Listo: salida.csv
        201 salida.csv
   numero,persona,taller,alta,cuota,correo,estado
   0001,P-112,Guitarra,2023-03-01,110,p112@example.org,activa
   0002,P-102,Violín,2023-03-04,130,p102@example.org,activa
   0003,P-177,Violín,2023-03-14,65,p177@example.org,activa
   ```

   On Linux, `wc` writes the number without spaces in front.

4. The workshop goes between quotation marks, because it has a comma inside: `"Canto, nivel inicial"`. Without them, “nivel inicial” would look like another piece of data and everything after it would shift one place.
5. They match each other and the screen, which says 200 enrolments and fees adding up to 19945:

   ```text
   exportacion.json: 200 registros, cuotas por 19945
   salida.csv: 200 registros, cuotas por 19945
   Coinciden
   ```

## 6. What each check sees

With the output untouched:

```text
bien   salida.csv tiene los 200 registros de la exportación, campo por campo
       Esto no mira qué le falta a la exportación: eso sale de la pantalla.
```

It says that the file has the 200 records of the export, field by field, and that this doesn’t look at what the export is missing: that comes from the screen.

| | `volver.py` | `check.sh` |
| --- | --- | --- |
| A record is missing | sees it | sees it |
| Two fees swapped | **doesn’t see it** | sees it |

Copy 1:

```text
exportacion.json: 200 registros, cuotas por 19945
prueba.csv: 199 registros, cuotas por 19835
NO coinciden
FALLA  0001: no está
```

Copy 2:

```text
exportacion.json: 200 registros, cuotas por 19945
prueba.csv: 200 registros, cuotas por 19945
Coinciden
FALLA  0001: cuota era «110» y quedó «130»
FALLA  0002: cuota era «130» y quedó «110»
```

1. 110 + 130 is the same as 130 + 110. The number of records doesn’t change either. The sum looks at the total, not at who each fee belongs to.
2. A piece of data R didn’t put in the export. Both programs compare with that file: if it isn’t there, for them nothing is missing.

## 7. What didn’t come

`grep` shows this line:

```text
    {"numero": "0041", "persona": "P-306", "taller": "Canto, nivel inicial", "alta": "2023-11-24", "cuota": 90, "correo": "p306@example.org", "estado": "pausada"},
```

| On the screen | In the export |
| --- | --- |
| Inscripción (enrolment) | `numero` |
| Persona (person) | `persona` |
| Taller (workshop) | `taller` |
| Empezó (started) | `alta` |
| Cuota por mes (monthly fee) | `cuota` |
| Cuota trimestral (quarterly fee) | It isn’t there. It’s worked out: `cuota` × 3 |
| Contacto (contact) | `correo` |
| Situación (situation) | `estado` |
| **Aviso (notice)** | **It isn’t there and can’t be worked out** |

2. The **notice**. It says who asked not to be written to. Without that, the school moves the emails to the new program and writes again to people who’d already said no. The quarterly fee is missing too, but nothing is lost.
3. **17.** The second line of the screen says so. The export can’t say it.
4. Ask R for the notices in writing, with the enrolment number. If it doesn’t give them, copy them from the screen before closing the account. Check that there are 17, with 17 different numbers that exist in `salida.csv`, and reread each one against the screen. Until you have them, no messages are sent from the new program.
5. 17 × 3 is 51 minutes: 21.25. Leaving now costs 3621.25, and divided by 150 that’s 24.1. It’s still worth it **from month 25**. This piece of data costs almost no money. What’s expensive is not having noticed.

The rehearsal shows that the seven pieces of data come out and can be read in another format. It doesn’t show that W takes them in properly, or that moving everything costs 2500.

## 8. The film club

| If the room… | With the contract | Month to month |
| --- | --- | --- |
| ends in month 18 | 150 × 36 = 5400 | 200 × 18 = 3600 |
| carries on to month 36 | 5400 | 200 × 36 = 7200 |

The contract costs 5400 in both cases. Month to month, 5400 is reached in 27 months: **the contract is worth it if the program is used for more than 27**.

One possible answer: “It’s true that the data comes out: we tested it. But that shows we aren’t tied on the technical side. The contract does tie us: if the room ends, we pay for 18 months without using anything, 1800 more than going month to month. If the room carries on, we save 1800. I wouldn’t sign for 36 months today. I’d ask them to let us leave without paying in month 18 if we aren’t lent the room. With that condition, I’d sign”.

Signing it as it is can also be defended, if you wrote that you think it’s more likely that the room carries on and that the film club can lose 1800 if it doesn’t. Since the same amount is won or lost, on average it’s worth signing if the probability of carrying on is higher than 50%. Two answers don’t hold: “nothing ties us”, and signing because it’s 50 less per month without saying that 1,800 is lost if the room ends.
