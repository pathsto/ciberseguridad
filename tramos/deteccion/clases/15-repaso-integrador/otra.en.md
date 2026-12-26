---
original: afcce7761d88
---
# Another week, another day

Do this part **on another day**. It’s the same work with another week, and the rehearsal for the stage’s assessment.

**Without help** until you ask for the answer: no solution, none of your queries from week 15, no assistant. You can look at the README sections that explain the tables, the library’s rules, the cards, how to fill in each file and what to do if something fails. If you don’t remember how something is written in SQL, look it up in the manual and note it down.

It’s 60 minutes. **Fictional case**, the same library.

## 1. Solve it (45 min)

1. Choose a number you haven’t used, from 1 to 999999, and write it down before building anything. If the `trabajo/` folder is still there, rename it first:

   ```sh
   bash preparar.sh 2731
   ```

   Put your number instead of 2731. What changes is the account or the agent, the day, which rule fails and how, the gap and the questions.
2. Complete everything, in whatever order you like. Before each query, what you expect to see.
3. Write the diagnosis of the rule and its test **before** asking for the answer. Fix it.

If you haven’t finished after 45 minutes, write down which step you’re on: that’s the one worth reviewing. Carry on until you finish, that day or another, before asking for the answer.

## 2. Compare it (15 min)

1. Write what you trust least. Then:

   ```sh
   bash check.sh
   bash check.sh regla
   python3 semana.py respuesta en
   ```

2. Submit:
   - the number of the week and how long it took you;
   - what you found, what got away from you and whether the gap was stated in the note;
   - which rule was failing, with the test that showed it;
   - what you did better than with week 15 and which mistake you repeated.

If you repeated a mistake, go back to the class in the stage that covers that step and try another day with one more number. If something in the programs fails, write down the number and the message, and look at the README.
