---
original: ddb549ec2473
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3. If yours says something else, yours counts: note it down and look for the cause.

## 1. Look at a hash and read two sources

- Each hash has 64 characters, and none looks like another, even if the templates look alike. They match `HUELLAS.txt`: both were computed from the same bytes.
- **The condition.** §3.1 compares with the hash that was generated at the beginning. It holds if that hash really is the original one. §4.2.1 adds someone who changes the data **and** computes a new hash. A possible sentence: “if the hashes match, the data hasn’t changed, provided that nobody who could change it was also able to change the stored hash”.
- **MD5.** It’s not acceptable where collision resistance is required, as in digital signatures. For finding a preimage, the best attack the RFC cites, from 2011, takes 2^123.4. The RFC doesn’t say MD5 is still a good choice: it advises against using HMAC-MD5 in new designs.

**What this doesn’t show:** that the templates are right. The workshop’s list and the files arrived together.

## 2 and 3. Predict and count

| | Calculation | What came out |
| --- | --- | --- |
| Any pair | 1.25 x 4,096 = about 5,100 | Average of 20 rounds: 5,074. The lowest, 1,757; the highest, 10,367 |
| Match the given one | 16,777,216 | Round 2: 11,134,070. Round 6: 2,230,618. Average of 40 rounds: 16,450,712 |
| How many times more | About 3,300 | With the averages, about 3,200 |

It’s fine if in the prediction you put 4,096 or 4,800 for the pair: they’re other ways of rounding the same calculation. 8 million isn’t fine: the task doesn’t split in half.

- `vistas` stores, for each truncated hash, the text that gave it. Attempt 100 is compared with the 99 before it.
- In `par-a.txt` and `par-b.txt` the first 6 digits match, `b1a8a1`, and nothing else: the full hashes are different. You didn’t find a collision of SHA-256, but of a truncated version.
- `buscar_dado` doesn’t need a dictionary, because it always compares with a single hash:

  ```python
  def buscar_dado(ronda):
      buscada = recortada(DADO)
      intentos = 0
      while True:
          intentos = intentos + 1
          texto = f"Plantilla de prueba {ronda}-{intentos}"
          if recortada(texto) == buscada:
              return intentos, texto
  ```

- **The table of 40 rounds.** The average is close to the calculation. Half of the rounds are below 10.5 million, because a few very long ones, like the one with 91 million, raise the average. That’s why a single round neither confirms nor refutes the calculation.

**The 6 digits over the phone: no.** Matching a truncated hash took 6 seconds on the test machine. Whoever wants to change a measurement can try variants of their false template, for example by adding spaces, until the 6 digits match. For a cut-off download it would be enough, but the workshop is asking to detect a deliberate change.

**What this doesn’t show:** that full SHA-256 is impossible to match. It shows how the count grows with the length. That there’s no shorter way is supported by the years of study of the algorithm, not by this count.

## 4. Change the file and the list

| Check | `borde` | `escalera` | `roseton` |
| --- | --- | --- | --- |
| Monday, with the folder’s list | OK | OK | OK |
| Tuesday, with the piece added | OK | OK | **FAILED** |
| Tuesday, with the list rebuilt | OK | OK | **OK** |
| Wednesday, with Monday’s notebook | OK | OK | **FAILED** |
| Wednesday, with Wednesday’s notebook | OK | OK | **OK** |

- To rebuild the list, the same command the workshop uses was enough. No secret was needed: SHA-256 has no key.
- Monday’s notebook warns because it was written before. Wednesday’s was written from the already changed template: it’s well kept and confirms the change.

A possible table for the place of the list:

| Place | Who can write | Who updates it | When it fails |
| --- | --- | --- | --- |
| The same folder | Whoever publishes templates | Any of them | If someone gets that account |
| Another page, with a separate account | Only the manager | She does, when approving a change | If they get that account too, or if she updates without looking |
| Paper, handed over in person | Nobody, once printed | The manager, with another printout | If it goes out of date and someone gets used to ignoring the `FAILED` lines |

Choosing the second or the third is fine, if you said who updates it. The first is only useful for noticing damage in the download.

**What this doesn’t show:** who added the piece, or that Monday’s list was the right one. If someone had got in on Sunday, Monday’s notebook already recorded the change.

## 5. Six situations

Round 3:

| | Answer | What decides it |
| --- | --- | --- |
| A | `late` | The program computed the list that night, with the template already changed |
| B | `reach` | The agent can write in both places. No bad intention is needed |
| C | `reach` | There are two pages and a single account |
| D | `warns` | The list is out of reach and was recorded before |
| E | `late` | The notebook is well kept, but it recorded what had already changed |
| F | `warns` | What changed is the list. It gives `FAILED` all the same, and the templates are fine |

In other rounds the situations and the order change. If `check.sh` says “Todo coincide” (everything matches), your decision is right.

F is the most confusing one: a `FAILED` doesn’t accuse the file. It says the two don’t correspond.

## 6. The tower clocks

**Verdict:**

1. **Unsupported.** C compares with a list the agent regenerated on 6 March (E), so it describes the files as they were that day. Besides, D contradicts it for `sur.cfg`. “Wrong” is fine too, if you based it on D.
2. **Correct.** B and D support it: the letter was written on 3 March, Iván has it and it carries the full hashes. It doesn’t say whether they changed in between and came back, and to load them today you don’t need to know.
3. **Unsupported.** It could have: it has the account (A) and it was in the folder (E). But Ruth uses the same account, and the log doesn’t say it changed any content. It may be a correction by Ruth after the letter.
4. **Wrong.** The account `publicar` writes on the whole server (A). Another folder is still within reach of the same ones.
5. **Wrong.** With 6 digits, matching a hash took seconds or minutes in part 3. The letter works because it’s complete and off the server.

**Today:** `norte.cfg` and `puerto.cfg` can be loaded. `sur.cfg` can’t. Ruth is asked by phone or in person whether she approved a change to `sur.cfg` after 3 March. Not through a file on the server, where the same account writes.

- **If she approved it:** she should dictate or send the full hash of the approved version, computed from **her** copy. It’s loaded only if it matches. The fact that she approved a change doesn’t prove it’s this one.
- **If she didn’t approve it:** it isn’t loaded. The version from 3 March is recovered from a copy of Ruth’s and compared with the letter. The different file is kept to find out what happened.

**The reference:** off the server, in a place where `publicar` doesn’t write. The letter works; so does a page with an account only Ruth has. She updates it when she approves an adjustment, not a program when a file changes. Separately, the agent should have its own account: that way the log tells who did each thing.

**What can’t be known:** who changed `sur.cfg`, when, which line changed or whether the change was good.

The most tempting mistake is 3. The agent’s log appears right between the two dates, and you fill in what’s missing. E shows that it rebuilt the list, and that’s enough not to use it. It’s not enough to say it changed the adjustment.
