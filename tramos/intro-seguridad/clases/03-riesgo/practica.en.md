---
original: 148b3ffd2fb6
---
**Help allowed:** no help. Use only the class and its lab. Work by hand, without automating the count or opening the solution.

# Saturday at the grocery store (189 min)

**Fictional case.** The owner will not accept losing a whole shift. She wants to know what to deal with before opening and what can wait until Monday. The store's three lists are used to restock merchandise. Every account on the map is needed during the shift. If three or more are missing at the same time, they cannot open. With one or two fewer they keep selling, although they lose some orders.

Before each test, write down what you expect to see. Afterwards, write down the command or walk-through, the result, the difference from your prediction and what it does not prove. Do not paste people's names, personal paths or account data.

## 1. Choose a provisional priority (30 min)

Use the corner store's criteria for the next month. Build three rows with scenario, likelihood and indicator, impact and reason, concrete response, person responsible and test. Write down what is missing without making up data.

- Every week there are unapproved stock differences. Sales are lost for lack of merchandise, but the shop stays open.
- Once this month the specials sign got erased. They replaced it before opening without losing sales.
- There is no history of lost accesses. The owner fears losing the account the others depend on most.

Choose one row to deal with first. Write down what finding would make you move it.

## 2. Rebuild the shift (45 min)

On Linux or macOS, follow the README in `tramos/intro-seguridad/labs/03-riesgo`. From the lab folder, `bash preparar.sh` generates your round. Do it only once and go in with `cd ./trabajo`. If it fails, stop.

You can only create new files in `ensayo/`, correct one list in `datos/` and fill in `respuestas.txt`. Leave the references, the packages and the map untouched. Do not use external files.

```sh
cat cierre.sha256
cat registro.txt
sha256sum datos/*.csv
```

If there is no `sha256sum`, replace it throughout the class with `shasum -a 256`. The record is complete and reliable for this round: each line gives the hash and the path of an approved later change. Without a later line, the closing applies.

Build a table per path with current hash, closing, later authorization and decision. Choose what to keep and what to restore. Do not modify anything yet.

## 3. Test two copies and recover a list (50 min)

Write down whether you expect both to work. List the two packages with `tar -tzf norte.tar.gz` and `tar -tzf sur.tar.gz`. For each one, copy the exact internal path of the pending list. Use this model twice, replacing the CAPITALS. Choose different new destinations, for example norte.csv and sur.csv.

```sh
tar -xOzf PAQUETE RUTA > ensayo/DESTINO && echo listo
```

The `listo` message appears only if the extraction finishes correctly. Require that message and no error message. If it fails, do not use that output. Check the names and repeat with another new destination.

Compare `sha256sum ensayo/*.csv` with the chosen reference. Read each result with `cat`: you expect a line of units and a quantity. If none matches the approved hash, stop. If there is a valid one, save your selection under the fixed name the lab checks:

```sh
cp ensayo/ELEGIDA ensayo/prueba.csv
sha256sum ensayo/prueba.csv
```

Only after confirming the hash, copy with `cp ensayo/prueba.csv datos/NOMBRE.csv` over the only pending list. Check the three hashes against your table again. What would you have lost by restoring the whole package?

## 4. Find the master key (44 min)

With `cat mapa.csv`, draw one card per access. On each one, separate the numbered paths. A dash indicates an independent in-person path. Take one access at a time as lost for the whole shift, even if it has a dash. Use a clean sheet for each start.

Write down, per round, the new names that lose all their paths. Use the losses from the previous round and the accumulated ones. You stop when a whole pass adds nothing. Count each name once, without the initial one. Hand in the seven totals, the rounds of the worst case and one path that still works despite the loss of another.

Add on paper an independent path to an affected account and repeat the worst case. Is it enough to open? Do not edit the map. Keep the original result for the check.

## 5. Check and review the matrix (20 min)

Fill in `respuestas.txt` with a simple text editor. Keep the four lines, with no spaces or quotes, and a final line break: `archivo=` followed by the name with .csv and no folder, `copia=` with the full name of the package, `llave=` with the initial access and `total=` with the number of additional losses.

Predict what `bash ../check.sh` will accept or reject. Run it and compare. If it fails, document the correction and repeat the test. The checker does not evaluate your reasoning.

Before opening the solution, hand in tables, rounds, predictions, brief outputs and limits. Correct the priority with a test and compare it with the second option. For each row, state what risk remains and when you would review the decision.
