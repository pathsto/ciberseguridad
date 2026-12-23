---
original: 9232a55fbdc5
---
# The notes on the loans program

Fictional case. Someone left these notes for whoever takes over the astronomy group’s program. They are about the programs in this class: `abrir` turns on foreign keys, `registrar_prestamo` does both writes in one `with con` and `abrir_solo_lectura` uses `mode=ro`. **Three of the nine notes are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever takes over**
>
> 1. Searching for a surname that is not there returns an empty list and not an error, so the program has to ask whether there are rows before using the first one.
> 2. Searching for an empty text does not bring all the members: the function compares for equality and none of them has that surname.
> 3. If the subtraction fails, the loan inserted before it is undone, because both writes are in the same block and the exception leaves it.
> 4. The `try` can go outside or inside the `with con`: in both cases the error is caught and nothing is left half done.
> 5. A loan for a member who does not exist is rejected because `abrir` turns on foreign keys. Another program that opens the same file without turning them on could save it.
> 6. For each person to choose the order of the list, `ORDER BY ?` is enough, passing the name of the column as a value.
> 7. Passing `("Luna")` without the comma fails, because Python hands over a four-letter text and they are taken as four values.
> 8. I tested the agent’s connection with a loan for member 99. `FOREIGN KEY constraint failed` came out: that proves it cannot write.
> 9. The agent’s function does not show email addresses because its query does not ask for them. If we gave it the connection instead of the function, it could read them even though it is read-only.

With these notes, someone will change the program without testing everything again.
