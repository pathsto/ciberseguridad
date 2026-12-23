---
original: ecea695a2cea
---
# Solution: the notes for whoever carries on

The wrong ones are **2**, **6** and **9**.

## The three wrong ones

**2. The hash protects the table, not the cookie.** Whoever copied the cookie has the whole identifier. They present it, the server works out its hash and finds the row. **Evidence:** in `reglas.txt`, the `recién entró` (just signed in) row: the copy gets in with all the rules in place. **Smallest test:** sign in with Ana, copy the browser and ask for the list with the copy: it answers 200. **What it took to notice:** asking who has what. What is no use for getting in is what is read in the database.

**6. Deleting the cookie speaks to only one browser.** It is what the table did as it came. **Evidence:** in `tabla.txt`, in the `salió` (signed out) row, Ana’s browser does not get in and the copy does. **Smallest test:** remove the `DELETE` from `salir`, copy the cookie, sign out and ask for the list with the copy: it gets in. With the `DELETE`, it does not. **What it took:** looking at the copy as well as at the browser that signed out. Deleting the cookie is fine; what is wrong is that it is enough.

**9. At 9 hours without use both limits are exceeded.** Even without the total, the session does not get in for lack of use, and the test goes on passing. **Evidence:** the 30-minute rule, which is in the statement itself. **Smallest test:** remove the condition on `creada` from the query and run that test: it still passes. The one that moves 20 minutes at a time, with a request each time, fails. **What it took:** asking which other rule could give the same result.

## The correct ones that look like them

- **1** comes from the table of rules. The `salió en el teléfono` (signed out on the phone) row of `reglas.txt` shows it. Another application could decide the opposite.
- **3** is the row that changed between `firmada.txt` and `tabla.txt`. In the signed one, the copy’s data never finds out about the sign-in.
- **4** is correct: each request starts the count again. It looks like 9 because it is about the total, and here the session is in use.
- **5** is correct. The test client does not apply that attribute.
- **7** applies to the password change the same as to the sign-in. Deleting “all except this one” would let in that browser’s copy.
- **8** is also about a row that stays, like 6. The difference is that here the query rejects it. In 6, nothing rejects it.
