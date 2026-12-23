---
original: 30f8a4460b63
---
# Without a name doesn't mean without a person (11 min)

**Fictional case.** A gym wants to show a physiotherapist which injuries come up, to plan a class. It takes out the names and is left with this. Each row is a different person:

| Row | Born in | Neighbourhood | Injury |
|---|---|---|---|
| 1 | 1990 | Puerto | shoulder |
| 2 | 1993 | Puerto | knee |
| 3 | 1971 | Cerro | back |
| 4 | 1978 | Cerro | back |
| 5 | 1985 | Cerro | knee |
| 6 | 1989 | Cerro | shoulder |

A neighbour knows that a certain person is in the spreadsheet, was born in 1985 and lives in Cerro. There's only one row like that: row 5. Now the neighbour knows what injury that person has. It didn't take a name.

## Two kinds of columns

- The year and the neighbourhood don't point to anyone separately. **Together**, sometimes they do. They're called **quasi-identifiers**: they're what someone from outside may know.
- The injury is the **sensitive attribute**: what that outside person doesn't know yet and shouldn't find out.

It happens on a large scale too. With data from the 1990 United States census, Latanya Sweeney estimated that five-digit ZIP code, gender and date of birth were probably enough to tell apart 87% of the population. It's an estimate for that country and that year, not a rule for any spreadsheet.

## Counting repetitions

The count is done **only with the quasi-identifiers**. In the gym's spreadsheet there are six combinations of year and neighbourhood, and all six appear only once.

One way out is to make the year less precise. With decades, three groups are left:

| Born in | Neighbourhood | Rows | Injuries |
|---|---|---|---|
| 1990 to 1999 | Puerto | 2 | shoulder, knee |
| 1980 to 1989 | Cerro | 2 | knee, shoulder |
| 1970 to 1979 | Cerro | 2 | back, back |

Now the neighbour gets to two rows and can't tell which one is that person's. When every combination appears at least *k* times, the spreadsheet is said to meet **k-anonymity**. Here *k* is 2: the smallest group decides, not the average. The other way out is to remove a whole column.

There's a cost. With decades you can no longer answer how many people were born before 1975. If someone needed that, it's better to cut the years right there and count again.

## How far the count goes

- **A unique row doesn't prove that anyone has been recognised.** It says that whoever knows that data, and knows that the person is in the spreadsheet, can find their row.
- **There's no magic number.** The Spanish data protection agency says that a higher *k* protects more and can remove useful information. It asks you to look for a balance; it doesn't give one figure for everyone.
- **The count doesn't look at the sensitive column.** Look at the third group again. It has two rows, just like the others. What can the neighbour find out about someone who's in it? Think about it before the check.

## Read the source

If you read Spanish, open the [Spanish agency's technical note](https://www.aepd.es/guias/nota-tecnica-kanonimidad.pdf) and read **section III**, from page 2 to page 4. Compare its tables 1 and 2: one meets the condition with *k* equal to 2 and the other doesn't. Look for the rows that explain it. If you don't, in English you can read the abstract and the beginning of the introduction of Sweeney's paper, linked below: it explains the problem, not the count.

## To take away

- A use of data has five pieces. If one changes, the decision may change.
- Before asking for data, ask what can no longer be done without it.
- Without names, count the combinations that someone from outside could know. The smallest group decides.
- After counting, look at the sensitive column and at who you're going to give the spreadsheet to.

> **Sources:** Spanish Data Protection Agency, [La k-anonimidad como medida de la privacidad](https://www.aepd.es/guias/nota-tecnica-kanonimidad.pdf), sections II to V, in Spanish, and Latanya Sweeney (2000), [Simple Demographics Often Identify People Uniquely](https://dataprivacylab.org/projects/identifiability/paper1.pdf), abstract, © the author. Both, link and summary in our own words only. The gym's spreadsheet is our own.
