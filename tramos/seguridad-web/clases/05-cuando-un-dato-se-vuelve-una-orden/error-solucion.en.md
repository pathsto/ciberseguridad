---
original: f1a9d55f2d5c
---
# Solution: notes for the next function

The wrong ones are **2**, **4** and **9**.

## The three wrong ones

**2. Saving well says nothing about how it is used later.** The `?` in the `INSERT` made the text go in exactly as it was. The command was built in another function, `aplicar_filtro`, which read it from the database and pasted it. **Evidence:** in part 2, with that same `INSERT`, the filter `x' OR titulo LIKE '` brought five rows, and Ana has three. **Smallest test:** save that filter with the unfixed version and apply it. **What it took to notice:** looking for where the command is built, not where the data comes in.

**4. A parameter is a value, not a column.** With `AND ? < ?`, the database compares the text `costo` with the value, without looking at the column. The result is the same for every row. **Evidence:** reading 2 shows the same with `ORDER BY ?`. **Smallest test:** ask for the ones costing less than 10000. With the list of fields, 5 comes back; with the field as a parameter, none does. **What it took:** asking whether that part is data or part of the command. It does not open an injection: it breaks the filter without giving an error.

**9. Without a shell there is another reader left.** The label program also interprets its arguments, and one that starts with hyphens can be an option. **Evidence:** the intermediate step in part 4, with the list and no `--`, where one of the two tests still failed. **Smallest test:** take out the `--` and print `--copias=99`: out come 99 labels with no title. **What it took:** counting the readers. The list takes out the shell, and the `--` speaks to the program.

## The correct ones that look like them

- **1** talks about something pasted and is right, because what is pasted is your own. 4 wants to remove a list of that same kind.
- **3** starts from the same filters as 2. The difference is when: before the fix they changed the query, and now they do not.
- **5** is correct: a test that passes before and after does not notice the difference.
- **6** is correct. The second one is neither rejected nor cleaned. It is searched for, and it is not there.
- **7** describes what 9 denies. Both talk about the list without `--`.
- **8** is correct. In the list, the title arrives whole, and a quote means nothing to the label program.
