---
original: b7a69f8886c7
---
# Two paths (8 min)

**Fictional case.** The El Alero hardware store receives two catalog searches. One person searches for “rasp”, another for “sandpaper”. In both cases the database has to be asked to return the products whose name matches the chosen value.

A **query** (*consulta*) is a request to the database. SQL is a language for expressing requests like that. On a sheet, draw two columns:

| Agreed job | Value sent by the person |
| --- | --- |
| Search by name | rasp |
| … | sandpaper |

Fill in the second row. Then cover the right-hand column. You should be able to describe the whole job even without knowing the word. Now cover the left one: “sandpaper” on its own does not tell you whether you had to search for, count or reserve products.

The risk of **SQL injection** (*inyección SQL*) appears when a piece of data supplied by someone can become part of the instructions the database interprets. The consequence could be a different query from the one intended, even one that reveals private information. You do not need to recognize strange words to explain the problem. What matters is who fixes the job.

In a **parameterized query** (*consulta parametrizada*), the program fixes the structure of the instruction and delivers separately the values that fill the planned places. That way, for that search, the word takes the place of a piece of data and does not decide which operation is carried out. The two columns on paper represent that separation; drawing them does not prove that the shop implements it.

**Complete the reason.** The shop documented that the name must have between two and forty letters. A team proposes treating the separation as solved with that rule. Before going on, write: “I know … about the name. To know how the database receives it, I still need …”.

Keep that reason to contrast it with the explanation of the second case in the check. Keep the drawing. On the next page the same word is going to change destination.

**Sources.** OWASP Developer Guide, [Secure Database Access](https://devguide.owasp.org/en/04-design/02-web-app-checklist/03-secure-database-access/), parameterization, original English edition; the class card links its official Spanish translation, [Acceso Seguro a Bases de Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/03-secure-database-access/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). OWASP Top 10 Proactive Controls, © OWASP Foundation 2024, [C3: Validate all Input & Handle Exceptions](https://top10proactive.owasp.org/the-top-10/c3-validate-input-and-handle-exceptions/), “Threats” and “Implementation”, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Summary and adaptation into plain language. Our own cases and instructions.
