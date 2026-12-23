---
original: c4acbb46f8ac
---
# What the data can’t prove

## A key that doesn’t fail and is wrong

Let’s go back to the four scores from the fictional contest and try (jurado, puntaje): “Inés, 8”, “Omar, 8”, “Inés, 6”, “Omar, 9”. No combination is repeated. With this data, we can’t rule it out.

Now read it as a rule: “a judge can’t give the same score twice”. Nobody decided that. The next day Inés tastes jar 30 and gives it an 8:

```text
Runtime error near line 12: UNIQUE constraint failed: puntajes.jurado, puntajes.puntaje (19)
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
filas que entraron|4
```

The database rejected a true score. The key didn’t break the next day: **it was already wrong**, and the first four rows weren’t enough to show it.

A key talks about all the rows the table will ever have, including the ones that don’t exist yet. Two rows that match rule it out for good. A thousand that don’t match only say that it hasn’t happened so far.

## So who decides?

What decides is a **rule** from the people who use the data. In the contest, the written rule is: “each judge scores each jar only once”. That rule supports (frasco, jurado): if two rows appear with “14, Inés”, one is extra or wrong.

For every key you couldn’t rule out, ask three questions:

1. **What rule does it state?** Write it as a sentence: “there can’t be two ___ with the same ___”.
2. **Who stands behind it?** Written regulations, a person in charge, a numbered receipt book. If nobody knows the rule, ask.
3. **What permitted case would break it?** Look for a fact that could happen and that the key would reject. If there is one, the key doesn’t work.

## Not too few, not too many

If one more column seems safer, try (frasco, jurado, puntaje). It isn’t repeated either: if two rows differ in jar or in judge, they also differ in the three together. But look what happens when someone loads “14, Inés, 5”:

```text
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
14|Inés|5
filas que entraron|5
```

It got in. Now the table says that Inés gave the same jar an 8 and also a 5, and the rule doesn’t allow that. **Adding columns to a key makes it more permissive, not stricter.** With (frasco, jurado) the database would have rejected that row.

A key that’s too short rejects true facts. One that’s too long lets in what the rule forbids. You’re looking for the one that has the columns the rule names, and no others.

## A number made up to identify

Many tables add a number: a receipt number, an order number, an employee number. It works as a key if someone guarantees that it isn’t repeated. It’s worth asking: some receipt books start again every year.

That number also has a limit. A program sends an order, the connection drops and it sends it again. If the second attempt gets a **different** number, to the database they’re two different orders and it accepts both. The key stops the number from being repeated, not the fact. The same goes whether it’s a person, a script or an agent that tries again.

## To take with you

- A row states a fact. If you can’t read it as a sentence, you don’t know what the table holds.
- Two rows that match in all the key’s columns rule it out. Not finding them doesn’t prove it.
- A key needs a rule that supports it, and someone who stands behind that rule.
- A rejected row can be true. Count how many got in and, if some are missing, check the key before the row.

> **Source:** that a key depends on an assumption about the organization and has no extra columns, adapted from [chapter 8](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.08%3A_The_Entity_Relationship_Data_Model), “Candidate key”, and that the rules come from the people who use the data, from [chapter 9](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), “Business Rules”, of Database Design, 2nd edition: chapter 8 by Adrienne Watt; chapter 9 by Adrienne Watt and Nelson Eng. In English, under a CC BY license (the page doesn’t give the version). Changes: translation, shortening and our own examples. The outputs are real, from SQLite 3.51.0.
