---
original: 93000b765ea6
---
# Solution: the notes for whoever comes next

The wrong ones are **3**, **6** and **7**.

## The three wrong ones

**3. The page says that something failed, not how the database ended up.** They are two different things, and each needs its own test. **Evidence:** in part 2, Tomás already got a 500 and repair 3 ended up finished, with its comment. **Smallest test:** put the three `commit` back and leave the page fixed. The page test passes, and the one that compares before and after fails. **What it took to notice:** asking what each test looks at. The page one does not read the database.

**6. `objeto` says which account was tried, not who tried it.** It is right that `actor` stays as `null`, and the reason is another: nobody knows who it was. **Evidence:** in part 2, someone who was not Ana typed `ana` and a line break, and that text ended up in the log all the same. **Smallest test:** from a visit with no session, sign in with the name `bruno` and any password. The event names Bruno in `objeto`, and Bruno did nothing. **What it took:** separating what someone typed from what the program checked.

**7. The message of an exception can repeat the data that caused it.** That Python writes it does not mean that everything in it comes from Python. **Evidence:** reading 3 shows it with `int`. **Smallest test:** in a terminal, `python3 -c 'int("tornillo-verde-83")'`. The last line ends with `'tornillo-verde-83'`. **What it took:** thinking about which message comes out when what fails is a password or a piece of personal data.

## The correct ones that look like them

- **1** is correct. Catching everything is a problem when it hides the error or turns it into a yes. Here it denies and leaves an event.
- **2** is about the same operation as 3. One looks at the order between saving and recording; the other confuses the page with the database.
- **4** is correct: the reference is random and gives no access.
- **5** is correct. The name stays whole and in its field. Rejecting it or replacing the break with a space also works; it was not necessary.
- **8** is correct because of the order of the questions. With everything inside the `try`, Bruno and Tomás would not see it either: just as closed, and worse for them.
- **9** is correct. The log has two events for that request: the check that failed and the denied “ver”. Giving the 404 a reference would not be wrong, and it is not needed.
