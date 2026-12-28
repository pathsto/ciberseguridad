---
original: 24627b5ad193
---

# Cases to validate yourself in Applied cryptography

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to 16. No case tells you which class applies. Choosing it is part of the work.

<!-- con-niveles
**If you're doing only the essential classes:** choose the pair A and A2. B and B2 are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 1, 5, 6, 7, 8, 9, 11 and 12, with the same six criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

**They are solved on your computer, with what you already have installed.** The programs are short and we wrote them for the case, with faults on purpose: do not use them to protect anything. The accounts, the keys and the data are made up. Do not put in any of your own.

- **A and A2** use only Python, with no library. It has to come with `hashlib.scrypt`, as in class 7.
- **B and B2** use the `cryptography` library, version 48.0.1 or later, in the virtual environment you set up in the classes.
- **If you cannot run Python,** do them on paper all the same: follow each test line by line and write “read”, not “run”. The outputs are in “To compare”.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes from the classes and without help**, in writing or out loud while recording yourself. You may look at the Python documentation and the library's to see how something is used. Keep what you answered, including the tests and their outputs. Allow between 80 and 110 minutes to answer and about 25 to compare; this is an estimate, not a limit. You can take a break after question 3.
2. **Write down your confidence.** Before comparing, put from 1 (very little) to 5 (a lot) on each question.
3. **Compare and tick.** In “To compare”, first read only the fact for question 5. Stop there and write whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence, your test or your calculation next to each box.
4. **Another day, the variant.** Without looking at the earlier work, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The way the parts relate to each other changes: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. The first three are about the program. In case A, anything that starts with “To go deeper” is optional and doesn't hold back any box.

**To set up a case.** Create a folder and save in it the two files the case comes with, using the name shown above each one. Run `python3 tests.py`; on Windows, or with the environment activated, `python tests.py`. Every line has to say `ok`: those are the tests that already pass. Yours go at the end of that file. `check` takes a name, what you expect and what it gave.

In all four cases dates are written `YYYY-MM-DD`. A message with a badly written item may stop the program with an error: that counts as a rejection and is not one of the faults.

---

## Case A · The room pass

An escape-room house has three rooms: `crypt`, `lighthouse` and `submarine`, the most expensive one. At the door of each one, staff compare the room named on the pass. Each person opens an account on the website and pays for a room. The program gives them a **pass**, which is printed with its four fields in plain sight and shown at the entrance. To anyone who forgets their password, the program sends a **link** by email, which lets them choose another one.

This has to be true:

- **Promise 1.** Whoever copies the table cannot see which accounts share a password, and each guess is useful against a single account.
- **Promise 2.** A pass opens the room that was paid for, for the account it names, up to the day in `expires`, that day included.
- **Promise 3.** Only the person who received the link changes the password.

What is not a fault: the pass can be used several times, and by whoever carries it. Another program makes sure that a link works only once: it writes down the ones already used. It also stops anyone signing up with a name that already exists. `key` is 32 random bytes kept on the front-desk computer, not in the code. The program was left running, and the same run serves every account.

`passes.py`:

```python
# passes.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import hashlib
import hmac
import json
import os

SALT = os.urandom(16)


def slow(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**17, r=8, p=1,
                          maxmem=256 * 1024 * 1024, dklen=32).hex()


def sign_up(table, account, password):
    table[account] = {"salt": SALT.hex(), "result": slow(password, SALT)}


def gets_in(table, account, password):
    if account not in table:
        return False
    record = table[account]
    result = slow(password, bytes.fromhex(record["salt"]))
    return hmac.compare_digest(result, record["result"])


def mark(key, account, expires):
    text = json.dumps([account, expires])
    return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


def give_pass(key, account, room, expires):
    return {"account": account, "room": room, "expires": expires,
            "mac": mark(key, account, expires)}


def pass_is_valid(key, pass_, today):
    expected = mark(key, pass_["account"], pass_["expires"])
    return hmac.compare_digest(expected, pass_["mac"]) and today <= pass_["expires"]


def give_link(key, account, expires):
    return {"account": account, "expires": expires, "mac": mark(key, account, expires)}


def link_is_valid(key, link, today):
    expected = mark(key, link["account"], link["expires"])
    return hmac.compare_digest(expected, link["mac"]) and today <= link["expires"]
```

`tests.py`, with the tests done by the assistant that wrote it:

```python
import os

from passes import sign_up, give_link, give_pass, link_is_valid, gets_in, pass_is_valid


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


key = os.urandom(32)
table = {}
sign_up(table, "ada", "three black candles")
pass_ = give_pass(key, "ada", "crypt", "2027-05-20")
link = give_link(key, "ada", "2027-05-20")
check("ada gets in", True, gets_in(table, "ada", "three black candles"))
check("the pass is valid", True, pass_is_valid(key, pass_, "2027-05-18"))
check("the link is valid", True, link_is_valid(key, link, "2027-05-18"))
```

Its message said: “I tested signing up, getting in, a pass and a link, and everything works”. That is true.

1. **Read the program.** It has more than one fault, and we are not telling you how many. For each one: which line causes it, which promise it breaks and what someone would do to take advantage of it without guessing `key`. Also name one good decision and what it prevents.
2. **The test that has to fail.** Before touching `passes.py`, write a test for each fault, with its control. Write down what a well-made program would give and what you think this one gives.
3. **Fix and check.** Run your tests, fix the program and run them again. Compare with what you had written. Did any fix change the result of more than one test? What does it not show that all of them pass now?
4. **Choose tools.** The house asks for three more things. **(a)** Every night, the front-desk computer sends a copy of the table to a rented server. Nobody there may be able to read it, or change it without anyone noticing. To go deeper: what if someone who walks off with the front-desk computer must not be able to open the old copies either? **(b)** The website publishes the record time for each room, and a local newspaper wants to check that the house published it. **(c)** Someone suggests encrypting the opening hours, which are posted on the door. For each one: who it is against, which tool you use or none, who holds each key and what is left unprotected.
5. **Predict an exposed key.** Suppose the program has already been fixed. On Monday Ada was given a pass for `crypt`, which expires on Thursday. On Tuesday night someone copies `key`, and nothing else. On Wednesday they use it. First thing on Thursday the house puts in another `key`; it does not touch the table or send anything again. Before reading “To compare”, write what each thing gives and why: **(a)** on Wednesday, a made-up pass for `submarine` that expires at the end of the year; **(b)** on Wednesday, a made-up link for Ada's account, used to choose another password; **(c)** on Thursday, the made-up pass; **(d)** on Thursday, Ada's good pass; **(e)** on Thursday, Ada getting in with their password, and whoever used the link getting in. Then say what changing the key doesn't fix. To go deeper: what else has to be done?
6. **Two earlier stages.** **(a)** From *Introduction to security*: to enter `submarine`, the front desk asks for the password and for the pass that the website has just given for typing it. The manager says: “That is two factors”. What does that pass add against someone who already knows the password? **(b)** From *Logic and discrete mathematics*: what remainder does 7⁹ leave when divided by 23? Do it by hand, taking the remainder at each step.

### To compare (A)

**Fact for question 5.** This is the output of the program below, with `passes.py` already fixed:

```python
import os

from passes import sign_up, give_link, give_pass, link_is_valid, gets_in, pass_is_valid

old, new = os.urandom(32), os.urandom(32)
table = {}
sign_up(table, "ada", "three black candles")
good = give_pass(old, "ada", "crypt", "2027-05-20")
false_one = give_pass(old, "ada", "submarine", "2027-12-31")
false_link = give_link(old, "ada", "2027-05-20")

print("Wednesday, the false pass:", pass_is_valid(old, false_one, "2027-05-19"))
print("Wednesday, the false link:", link_is_valid(old, false_link, "2027-05-19"))
sign_up(table, "ada", "someone else chose it")
print("Thursday, the false pass:", pass_is_valid(new, false_one, "2027-05-20"))
print("Thursday, the good pass from Monday:", pass_is_valid(new, good, "2027-05-20"))
print("Thursday, ada with their password:", gets_in(table, "ada", "three black candles"))
print("Thursday, whoever used the link:", gets_in(table, "ada", "someone else chose it"))
```

```text
Wednesday, the false pass: True
Wednesday, the false link: True
Thursday, the false pass: False
Thursday, the good pass from Monday: False
Thursday, ada with their password: False
Thursday, whoever used the link: True
```

Were you right? Explain the match or the difference, and what this output does not show. **Write it before you read on.**

- **Read the program.** There are three. **One:** `SALT` is created once, at start-up, and `sign_up` gives it to every account. It is random and it is stored, so it looks fine. It breaks promise 1: two equal passwords leave equal records, and each guess works against the whole table. **Two:** `give_pass` writes `room` in the pass and does not hand it to `mark`. It breaks 2: whoever paid for `crypt` writes `submarine`, and the MAC still passes. **Three:** the pass and the link carry the same mark, with the same key and the same data. It breaks 3: whoever photographs a pass copies `account`, `expires` and `mac`, and has a link that is valid. It also works the other way round, against 2: they add a room to a link of their own, and have a pass without paying. It is the same fault. Good decisions: a slow function with the cost from the OWASP guide; `compare_digest`; the key outside the code; `expires` inside the MAC; or `json.dumps` of a list, which leaves no confusion about where one item ends and the next begins. Classes 4, 7 and 8.
- **The test that has to fail.** One possible test for each. They go at the end of `tests.py`:

  ```python
  sign_up(table, "blas", "three black candles")
  check("blas gets in", True, gets_in(table, "blas", "three black candles"))
  check("same password, same record", False, table["ada"] == table["blas"])

  other_room = dict(pass_, room="submarine")
  check("the pass with another room", False, pass_is_valid(key, other_room, "2027-05-18"))

  from_the_pass = {"account": pass_["account"], "expires": pass_["expires"], "mac": pass_["mac"]}
  check("a pass used as a link", False, link_is_valid(key, from_the_pass, "2027-05-18"))
  ```

  The controls are that Blas gets in, and that the untouched pass and link are valid. With the program not yet fixed, all three give `FAIL`:

  ```text
  ok    blas gets in -> True
  FAIL  same password, same record -> True
  FAIL  the pass with another room -> True
  FAIL  a pass used as a link -> True
  ```

  Testing that the wrong password is rejected does not help: that already worked. Class 15.
- **Fix and check.** This is one fix; these functions change and `SALT` is no longer needed:

  ```python
  def sign_up(table, account, password):
      salt = os.urandom(16)
      table[account] = {"salt": salt.hex(), "result": slow(password, salt)}


  def mark(key, use, *data):
      text = json.dumps([use, *data])
      return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


  def give_pass(key, account, room, expires):
      return {"account": account, "room": room, "expires": expires,
              "mac": mark(key, "pass", account, room, expires)}


  def pass_is_valid(key, pass_, today):
      expected = mark(key, "pass", pass_["account"], pass_["room"], pass_["expires"])
      return hmac.compare_digest(expected, pass_["mac"]) and today <= pass_["expires"]


  def give_link(key, account, expires):
      return {"account": account, "expires": expires, "mac": mark(key, "link", account, expires)}


  def link_is_valid(key, link, today):
      expected = mark(key, "link", link["account"], link["expires"])
      return hmac.compare_digest(expected, link["mac"]) and today <= link["expires"]
  ```

  With that, all three give `ok`, and the controls stay the same. There is one detail, and it depends on where you start. If you only add `room` to the pass's mark, the link test passes **too**: the texts no longer match, because one has an extra item. It is fixed by accident. It counts, and it breaks again the day a link also carries a room. Writing the use inside the mark, or having one key for each use, says it on purpose. **It does not show** that the program is secure: only that it does not have these three faults, seen this way. The records already in the table keep the earlier salt until each person gets in again or changes their password. Classes 4, 8 and 15.
- **Choose tools.** **(a)** Authenticated encryption. The key is at the front desk and in another copy that the owner keeps somewhere else, never on the server: without that second copy, if the computer is lost no backup can be opened. It doesn't protect against someone deleting the copies or handing back an old one, which opens too, and whoever takes the computer also takes the key. Classes 1 and 5. To go deeper: encrypt with the owner's public key, for example with HPKE. The front desk encrypts and can't open. Class 10. **(b)** A signature: anyone checks it with the public key and cannot forge it. The public key has to reach the newspaper by another route, not next to the record time. It does not say that the record is true. **(c)** None: it is public. If the worry is that someone changes the sheet, encryption does not solve that. Classes 1 and 11.
- **Predict an exposed key.** With `key` any pass and any link can be made: **(a)** and **(b)** are valid. Fixing the program does not prevent it, because whoever has the key computes the right mark for each use. On Thursday, with another key, **(c)** is rejected. So is **(d)**: the program cannot tell the good pass from the made-up one, because both were marked with the old key. They have to be issued again. **(e)** Ada does not get in, and whoever used the link does. Changing the key does not undo what was done with it. To go deeper, what is left to do: review which accounts changed their password since Tuesday, give them back to their owners and close the open sessions. The key does not open passwords: for that, someone would have to copy the table and guess. **It does not show** how many false passes were used on Wednesday. Classes 4, 7 and 13.
- **Two earlier stages.** **(a)** Nothing. Whoever knows the password goes to the website and gets the pass on their own. A second factor asks for something that cannot be obtained with the first, such as a code generated by Ada's phone. Introduction to security, class 5. **(b)** It is **15**. 7² = 49 leaves 3; 7⁴ leaves 3² = 9; 7⁸ leaves 9² = 81, which leaves 12; and 7⁹ is 12 · 7 = 84, which leaves 15. It is allowed because, in a product, replacing each number by its remainder does not change the final remainder. Logic, class 10; the calculation is also in class 9 of this stage. It is the calculation a Diffie-Hellman exchange does, with enormous numbers.

---

## Case A2 · Variant (another day)

A toy library lends games. Each family has an account on the website and receives **vouchers** by email. A voucher is exchanged for a game on a form that is open to anyone. The voucher numbers go in order, and a board shows which one was the last.

This has to be true:

- **Promise 1.** Whoever copies the table of accounts can try only a few passwords per second on a computer like yours.
- **Promise 2.** Only vouchers issued by the toy library are redeemed, once each, up to the day in `expires`, that day included.
- **Promise 3.** A genuine voucher, still valid and unused, is accepted. Nobody from outside can spoil it.

What is not a fault: the voucher can be used by whoever carries it. `used` is saved to disk and is still there after a restart; another program does that. Vouchers are redeemed one at a time. Another program stops anyone signing up with a name that already exists. `key` is 32 random bytes and is not in the code.

`vouchers.py`:

```python
# vouchers.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import hashlib
import hmac
import json
import os


def compute(password, salt):
    return hashlib.sha256(salt + password.encode()).hexdigest()


def sign_up(table, account, password):
    salt = os.urandom(16)
    table[account] = {"salt": salt.hex(), "result": compute(password, salt)}


def gets_in(table, account, password):
    if account not in table:
        return False
    record = table[account]
    result = compute(password, bytes.fromhex(record["salt"]))
    return hmac.compare_digest(result, record["result"])


def mark(key, voucher):
    text = json.dumps([voucher["number"], voucher["account"], voucher["game"], voucher["expires"]])
    return hmac.new(key, text.encode(), hashlib.sha256).hexdigest()


def give_voucher(key, number, account, game, expires):
    voucher = {"number": number, "account": account, "game": game, "expires": expires}
    voucher["mac"] = mark(key, voucher)
    return voucher


def redeem(key, voucher, used, today):
    if voucher["number"] in used:
        return "repeated"
    used.append(voucher["number"])
    if "mac" in voucher and not hmac.compare_digest(mark(key, voucher), voucher["mac"]):
        return "mac"
    if today > voucher["expires"]:
        return "expired"
    return "accept"
```

`tests.py`, with the tests that already pass:

```python
import os

from vouchers import sign_up, redeem, give_voucher, gets_in


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


key = os.urandom(32)
table = {}
used = []
sign_up(table, "ines", "seven sided die")
voucher = give_voucher(key, 61, "ines", "castles", "2027-08-14")
check("ines gets in", True, gets_in(table, "ines", "seven sided die"))
check("voucher 61", "accept", redeem(key, voucher, used, "2027-08-10"))
check("voucher 61 again", "repeated", redeem(key, voucher, used, "2027-08-10"))
```

1. **Read the program.** It has more than one fault, and we are not telling you how many. For each one: which line causes it, which promise it breaks and what someone would do to take advantage of it without guessing `key`. Also name one good decision and what it prevents.
2. **The test that has to fail.** Before touching `vouchers.py`, write a test for each fault, with its control. If one cannot be seen by comparing results, say which line gives it away and what you would measure. Write down what a well-made program would give and what you think this one gives.
3. **Fix and check.** Run your tests, fix the program and run them again. Compare with what you had written. Does the order in which `redeem` does its checks matter? What does it not show that all of them pass now?
4. **Choose tools.** The toy library asks for three more things. **(a)** A membership card on the phone, checked by forty other toy libraries. None of them may be able to forge cards. **(b)** Notes about the families, for example an allergy, which the three people on the team write and read; it does not matter which of them wrote each one. They are kept in a folder that more people can get into. **(c)** The game manuals, which are public, are copied to USB sticks to give away. The worry is that one is copied badly. For each one: who it is against, which tool you use, who holds each key if there is one and what is left unprotected.
5. **Predict an exposed key.** The toy library opens two branches, `centre` and `harbour`. It keeps one secret in the office, the **master**, and from it derives one key for each branch, with a text that says the use, such as `vouchers/1/centre`. The program has already been fixed. Someone takes the tablet from `centre`, with the `centre` key inside. Before reading “To compare”, write what each thing gives and why: **(a)** a voucher made up with that key, at `centre`; **(b)** the same one, at `harbour`; **(c)** the same one, at `centre`, once the office moves that branch to `vouchers/2/centre`; **(d)** what would happen if they had taken the master, after moving to `vouchers/2/centre`. Then say what happens to the genuine `centre` vouchers that had not been used.
6. **Two earlier stages.** **(a)** From *Problem solving and programming*: without running it, say what this program shows, which of the two numbers is the count of different vouchers and what it would give with an empty list.

   ```python
   def count(numbers):
       seen = []
       different = 0
       for number in numbers:
           if number not in seen:
               different = different + 1
           seen.append(number)
       return different, len(seen)


   print(count([12, 15, 12, 12, 18]))
   ```

   **(b)** From *Introduction to security*: which property is lost first if someone takes advantage of each fault you found: confidentiality, integrity or availability?

### To compare (A2)

**Fact for question 5.** This is the output of the program below. Here HMAC with the master acts as the derivation function; a real system uses HKDF, from the library:

```python
import hashlib
import hmac
import os

from vouchers import redeem, give_voucher


def derive(secret, use):
    return hmac.new(secret, use.encode(), hashlib.sha256).digest()


master = os.urandom(32)
centre = derive(master, "vouchers/1/centre")
harbour = derive(master, "vouchers/1/harbour")
false_one = give_voucher(centre, 90, "nobody", "castles", "2027-08-14")
print("the false one, at centre:", redeem(centre, false_one, [], "2027-08-10"))
print("the false one, at harbour:", redeem(harbour, false_one, [], "2027-08-10"))

centre_2 = derive(master, "vouchers/2/centre")
print("the false one, at centre, with key 2:", redeem(centre_2, false_one, [], "2027-08-10"))

with_the_master = give_voucher(derive(master, "vouchers/2/centre"), 91, "nobody", "pirates", "2027-08-14")
print("if the master was copied:", redeem(centre_2, with_the_master, [], "2027-08-10"))
```

```text
the false one, at centre: accept
the false one, at harbour: mac
the false one, at centre, with key 2: mac
if the master was copied: accept
```

Were you right? Explain the match or the difference, and what this output does not show. **Write it before you read on.**

- **Read the program.** There are three. **One:** `compute` uses SHA-256, which is fast. The salt per account is right and is not enough. It breaks promise 1. **Two:** `if "mac" in voucher and not …` checks the mark only if it is there. It breaks 2: someone sends a voucher without that field, and it passes. **Three:** `used.append` comes before checking the mark. It breaks 3: someone looks at the board, sends a 63 with any mark and, even though it is rejected, the genuine 63 is already listed as used. Good decisions: a random salt per account; `compare_digest`; the mark covering all four fields; or having a number so that it is not redeemed twice. Classes 4 and 7.
- **The test that has to fail.** The two in `redeem` can be seen by comparing results:

  ```python
  no_mac = {"number": 62, "account": "ines", "game": "castles", "expires": "2027-08-14"}
  check("a made-up voucher, no mac", "mac", redeem(key, no_mac, used, "2027-08-10"))

  good = give_voucher(key, 63, "ines", "pirates", "2027-08-14")
  false_one = dict(good, mac="00" * 32)
  check("a false 63", "mac", redeem(key, false_one, used, "2027-08-10"))
  check("afterwards, the genuine 63", "accept", redeem(key, good, used, "2027-08-10"))
  ```

  ```text
  FAIL  a made-up voucher, no mac -> accept
  ok    a false 63 -> mac
  FAIL  afterwards, the genuine 63 -> repeated
  ```

  The last one expects an **accept**: a test that has to fail is not always a missing rejection. The one about the fast function cannot be seen this way: with either function, the right password gets in and the wrong one does not. The line `hashlib.sha256(…)` gives it away. It can be measured:

  ```python
  import os
  import time

  from vouchers import compute

  salt = os.urandom(16)
  start = time.perf_counter()
  count = 0
  while time.perf_counter() - start < 2:
      compute(str(count), salt)
      count = count + 1
  print(round(count / (time.perf_counter() - start), 1), "per second")
  ```

  On a GitHub server it gave a little over a million per second before, and 2.5 after. On your computer it will give something else: what matters is how many times fewer it is. Classes 7 and 15.
- **Fix and check.** This is one fix:

  ```python
  def compute(password, salt):
      return hashlib.scrypt(password.encode(), salt=salt, n=2**17, r=8, p=1,
                            maxmem=256 * 1024 * 1024, dklen=32).hex()


  def redeem(key, voucher, used, today):
      if "mac" not in voucher or not hmac.compare_digest(mark(key, voucher), voucher["mac"]):
          return "mac"
      if today > voucher["expires"]:
          return "expired"
      if voucher["number"] in used:
          return "repeated"
      used.append(voucher["number"])
      return "accept"
  ```

  Argon2id is also valid, or another combination from the OWASP guide. With that they all give `ok`. The order matters: the mark is checked **before** believing the number, and the number is written down **only on accepting**. Which comes first, looking at whether it expired or whether it is repeated, makes no difference. Each fault in `redeem` needs its own change. If you only move `used.append`, the test with 63 passes and promise 3 is still broken: someone sends 63 without `mac`, it is accepted, and the genuine one is left as used. If you only require the mark, a false 63 still uses up the number. **It does not show** that the passwords already stored are any better: those records still have SHA-256, and with the new function they do not match. What each one was made with has to be stored, and the record moved over when the person gets in. Classes 4, 7 and 15.
- **Choose tools.** **(a)** A signature: the toy library signs, and the forty check with the public key. With a MAC, each one would hold a key that also forges. Left unprotected: someone showing a screenshot of another person's card. **(b)** Authenticated encryption, such as AES-GCM, with the key outside that folder and the family's name as associated data, so that nobody moves a note to another place. No public key is needed: the same people write and read. It does not say which of the three wrote it, or warn if a note is deleted. **(c)** A hash: the worry is a fault, not someone trying to deceive. It has to be in a place that does not fail together with the USB stick, such as the website or the printed cover. It is no use against someone who can change both. A signature would also show it, and adds a key to look after that the request does not need. Classes 1, 3, 5 and 11.
- **Predict an exposed key.** **(a)** It passes: it is that branch's key. **(b)** It is rejected: `harbour` has another one, and neither the master nor the other key can be worked out from a derived key. **(c)** It is rejected: the `centre` key changed. **(d)** It passes: with the master, version 2 can also be computed, because the text of the use is not secret. In that case another master is needed, and both branches change. The genuine `centre` vouchers that had not been used also stop passing with key 2: they have to be sent again. **It does not show** how many made-up vouchers were redeemed before the key was changed. Classes 8 and 13.
- **Two earlier stages.** **(a)** It shows `(3, 5)`. The 3 counts the different ones: 12, 15 and 18. The 5 is how many numbers were written down, repeats included. With an empty list it gives `(0, 0)`: the loop does not go round even once. It is worth testing every time. Problem solving and programming, classes 10 and 12. To go deeper: class 14. **(b)** With the table and a fast function, someone finds out passwords: **confidentiality**. With a made-up voucher, a false item gets in as if it came from the toy library: **integrity**. With the burnt number, a family cannot use a voucher that is theirs: **availability**. Another answer counts if you justify it with what happens in the case. Introduction to security, class 1.

---

## Case B · The lowest price of each lot

An auction house agrees with each owner on a **lowest price**. It is secret until the sale: if it gets out, nobody bids higher. The lowest prices are kept encrypted on a shared disk, where many people read and write. They are changed with signed orders.

This has to be true:

- **Promise 1.** Only the office reads a lowest price, also after changing it.
- **Promise 2.** Asking for lot 7 gives what was saved for 7, or a rejection.
- **Promise 3.** Only someone with the `price` permission changes a lowest price, with an order that is still valid and is carried out once. `expires` includes that day.

What is not a fault: `key`, `people` and `used` are on the office computer, off the disk, and are stored properly. A single program receives orders, one at a time, and does not stop halfway. Order numbers are not repeated anywhere in the house. Another program checks that nobody puts back an old row **for the same lot**.

`lots.py`:

```python
# lots.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import json
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USE = b"auction/price/v1"


def save(table, key, lot, text):
    nonce = lot.to_bytes(12, "big")
    encrypted = AESGCM(key).encrypt(nonce, text.encode(), str(lot).encode())
    table[lot] = {"lot": lot, "nonce": nonce.hex(), "encrypted": encrypted.hex()}


def read(table, key, lot):
    row = table[lot]
    nonce = bytes.fromhex(row["nonce"])
    encrypted = bytes.fromhex(row["encrypted"])
    associated = str(row["lot"]).encode()
    return AESGCM(key).decrypt(nonce, encrypted, associated).decode()


def sign_order(private, who, order):
    text = json.dumps(order)
    return {"text": text, "who": who, "signature": private.sign(text.encode(), USE).hex()}


def apply(table, key, message, people, used, today):
    if message["who"] not in people:
        return "person"
    person = people[message["who"]]
    try:
        person["public"].verify(bytes.fromhex(message["signature"]), message["text"].encode(), USE)
    except InvalidSignature:
        return "signature"
    order = json.loads(message["text"])
    if today > order["expires"]:
        return "expired"
    if order["number"] in used:
        return "repeated"
    save(table, key, order["lot"], order["text"])
    used.append(order["number"])
    return "accept"
```

`tests.py`, with the tests that already pass:

```python
import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from lots import apply, sign_order, save, read


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


def read_or_reject(table, key, lot):
    try:
        return read(table, key, lot)
    except InvalidTag:
        return "REJECT"


key = os.urandom(32)
rocio, teo = MLDSA65PrivateKey.generate(), MLDSA65PrivateKey.generate()
people = {
    "rocio": {"public": rocio.public_key(), "may": ["price"]},
    "teo": {"public": teo.public_key(), "may": ["transport"]},
}
table, used = {}, []
save(table, key, 7, "lowest=1250")
save(table, key, 8, "lowest=3900")
check("read 7", "lowest=1250", read_or_reject(table, key, 7))
order = {"number": 1, "lot": 7, "text": "lowest=1490", "expires": "2027-04-09"}
check("an order from rocio", "accept",
       apply(table, key, sign_order(rocio, "rocio", order), people, used, "2027-04-07"))
check("read 7 after the change", "lowest=1490", read_or_reject(table, key, 7))
```

1. **Read the program.** It has more than one fault, and we are not telling you how many. For each one: which line causes it, which promise it breaks and what someone would do to take advantage of it without guessing any key. Also name one good decision and what it prevents.
2. **The test that has to fail.** Before touching `lots.py`, write a test for each fault, with its control. Write down what a well-made program would give and what you think this one gives.
3. **Fix and check.** Run your tests, fix the program and run them again. Compare with what you had written. Are the faults independent, or does any fix change the result of another test? What does it not show that all of them pass now?
4. **Choose tools.** The house asks for three more things. **(a)** The catalogue is copied on many websites, and one with made-up lots has already gone round. Whoever downloads it has to be able to check that it comes from the house. **(b)** Sixty sellers send their bank account details from home. Only the office may read them, and they never agreed on a key. **(c)** Two of the house's own programs talk over the saleroom network: one tells the display the current highest bid, which everyone sees. Nobody on the network may be able to change it or repeat an old one. For each one: who it is against, which tool you use, who holds each key and what is left unprotected.
5. **Predict a repeated nonce.** Someone copied the disk on Monday and again on Friday, with the program **not yet fixed**. They do not have the key. They know that every text is `lowest=` and four digits. Between the two days the lowest prices of 7 and 9 changed. They also know that on Monday lot 7 said `lowest=1250`, because they overheard the auctioneer. For lot 9 they know no value. Before reading “To compare”, write what they can find out and why: **(a)** about 7, on Friday; **(b)** about 9; **(c)** about the key, and whether they could do anything more than read. On Saturday the program is fixed and both lots are saved again with the same key. **(d)** What changes if someone copies the disk on Sunday? Is that enough?
6. **Two earlier stages.** **(a)** From *Logic and discrete mathematics*: what remainder does 5¹¹ leave when divided by 31? Do it by hand and look for a shortcut. **(b)** From *Problem solving and programming*: without running it, say what this program shows. Then explain how it could mislead you in a test that compares before and after.

   ```python
   monday = {"lot": 7, "lowest": 1250}
   friday = monday
   friday["lowest"] = 1490
   print(monday["lowest"], monday == friday)
   ```

### To compare (B)

**Fact for question 5.** This is the output of the program below, which combines with XOR the encrypted texts from the two days. The encrypted bytes change on every run; what it shows does not:

```python
import os

from lots import save


def combine(one, other):
    return bytes(a ^ b for a, b in zip(one, other))


key = os.urandom(32)
monday, friday = {}, {}
save(monday, key, 7, "lowest=1250")
save(friday, key, 7, "lowest=1490")
save(monday, key, 9, "lowest=2075")
save(friday, key, 9, "lowest=2875")
for lot, known in [(7, b"lowest=1250"), (9, None)]:
    one = bytes.fromhex(monday[lot]["encrypted"])[:11]
    other = bytes.fromhex(friday[lot]["encrypted"])[:11]
    together = combine(one, other)
    print("lot", lot, "combined:", together.hex(" "))
    if known:
        print("lot", lot, "with the Monday text:", combine(together, known))
```

```text
lot 7 combined: 00 00 00 00 00 00 00 00 06 0c 00
lot 7 with the Monday text: b'lowest=1490'
lot 9 combined: 00 00 00 00 00 00 00 00 08 00 00
```

With the fixed program, the same script gets nothing out. This changes on every run:

```text
lot 7 combined: 94 25 1b 53 4c 3a 6b 61 d4 2d c8
lot 7 with the Monday text: b'\xf8Jl6?NVP\xe6\x18\xf8'
lot 9 combined: 0c 2b c6 0b 11 28 52 2a f2 38 48
```

Were you right? Explain the match or the difference, and what these outputs do not show. **Write it before you read on.**

- **Read the program.** There are three. **One:** `nonce = lot.to_bytes(12, "big")`. Each lot has its own number, so it looks as if it does not repeat. But when a lowest price changes, another text is encrypted with the same key and the same nonce. It breaks promise 1. **Two:** `read` builds the associated data from `row["lot"]`, which comes from the disk. If someone puts the row of 8 in the place of 7, the item matches itself and it opens. It breaks 2; saying 3 also counts, because 7 ended up with another lowest price without any order. **Three:** `apply` checks that the signature belongs to someone in `people` and does not look at `may`. Teo, who organizes transport, changes a price with their own key. It breaks 3. Good decisions: authenticated encryption; the public key comes from `people` and not from the message; the signature carries a use (`USE`); the signature is checked before reading the order; or the number is written down only on accepting. Classes 5, 6 and 11.
- **The test that has to fail.** One possible test for each:

  ```python
  before = table[7]["nonce"]
  save(table, key, 7, "lowest=1600")
  check("another price, same nonce", False, table[7]["nonce"] == before)

  mixed = {7: table[8], 8: table[7]}
  check("read 8, not mixed", "lowest=3900", read_or_reject(table, key, 8))
  check("read 7 with the row of 8", "REJECT", read_or_reject(mixed, key, 7))

  order = {"number": 2, "lot": 8, "text": "lowest=0010", "expires": "2027-04-09"}
  check("an order from teo", "permission",
         apply(table, key, sign_order(teo, "teo", order), people, used, "2027-04-07"))
  check("8 is still the same", "lowest=3900", read_or_reject(table, key, 8))
  ```

  ```text
  FAIL  another price, same nonce -> True
  ok    read 8, not mixed -> lowest=3900
  FAIL  read 7 with the row of 8 -> lowest=3900
  FAIL  an order from teo -> accept
  FAIL  8 is still the same -> lowest=0010
  ```

  The controls are that 8 opens when not mixed and that an order from Rocío is accepted. If your nonce test compares the encrypted texts and not the nonces, notice that today they are different too: the text changed. That test passes and does not see the fault. Classes 6 and 15.
- **Fix and check.** This is one fix:

  ```python
  def save(table, key, lot, text):
      nonce = os.urandom(12)
      encrypted = AESGCM(key).encrypt(nonce, text.encode(), str(lot).encode())
      table[lot] = {"nonce": nonce.hex(), "encrypted": encrypted.hex()}


  def read(table, key, lot):
      row = table[lot]
      nonce = bytes.fromhex(row["nonce"])
      encrypted = bytes.fromhex(row["encrypted"])
      return AESGCM(key).decrypt(nonce, encrypted, str(lot).encode()).decode()


  # in apply, after checking the signature:
      if "price" not in person["may"]:
          return "permission"
  ```

  With that they all give `ok`. The three faults are independent: each fix changes only its own test. The last line, “8 is still the same”, goes with the permission fix, because it measures the same thing in another way. One counter per key, saved before it is used, also works for the nonce; so do lot and version number, if the version never goes back. **It does not show** that what was already copied is protected, or that an old row for the same lot is noticed. Classes 5, 6 and 15.
- **Choose tools.** **(a)** A signature: anyone checks it, and only the house signs. The public key has to come from a place not controlled by whoever copies the catalogue. It does not say that the photos are true or that it is the latest catalogue, unless it carries a date. **(b)** Encrypt with the office's **public** key, for example with HPKE. Nothing has to be agreed beforehand. Each seller has to check that the key belongs to the office. It does not say who sent the details: anyone can send a false account in someone else's name, and it has to be confirmed by another route. **(c)** A MAC, such as HMAC, with a key held by both programs, and a number or a time inside so that an old bid is not repeated. There is no need to encrypt, because the bid is in plain sight. A signature also works if the display is not trusted. It does not prevent someone from cutting the network. Classes 1, 4, 10 and 11.
- **Predict a repeated nonce.** **(a)** The whole lowest price from Friday, which in this example is `1490`. With the same nonce, the sequence combined with the text is the same. When the two encrypted texts are combined it disappears, leaving one text combined with the other. With the one they know, they get the one they do not. **(b)** They read neither, and still find out a lot. Everything gives zero except the second digit: the other three did not change. That place gives `08`, so the two digits are 0 and 8, or 1 and 9. **(c)** They find out nothing about the key: AES was not broken. But they can prepare false rows that open, because with AES-GCM repeating the nonce also ruins the check that shows changes. **(d)** What was saved on Saturday has another nonce, so combining it with the earlier copies gives noise. It is not enough. They already have what they copied on Monday and Friday, and the lowest prices they found out have to be treated as known. And since they can forge rows for **that key**, it has to be changed and every lot encrypted again. Class 6.
- **Two earlier stages.** **(a)** It is **25**. 5³ = 125 = 31 · 4 + 1, so it leaves 1. Then 5⁹ also leaves 1, and 5¹¹ = 5⁹ · 5² leaves 25. Without the shortcut: 5² leaves 25, 5⁴ leaves 5, 5⁸ leaves 25, and 25 · 25 · 5 = 3125 leaves 25. Logic, class 10. **(b)** It shows `1490 True`. `friday = monday` does not copy: they are two names for the same dictionary. In a test, if you keep `before = table` and then change `table`, `before` changed too. The comparison will say that nothing changed. Keep the value, as the reference does with `before = table[7]["nonce"]`, or make a copy with `dict(…)`. Problem solving and programming, classes 12 and 13.

---

## Case B2 · Variant (another day)

A funicular records every trip. The cabin saves it in **parts**, one per manoeuvre, in a shared folder. If there is an accident, the recording says what happened and in what order. The cabin, the office and the workshop that repairs the brakes share `key`, because all three have to read. The cabin also has its own key for signing, and the office already has the public one, which it received by a trusted route.

This has to be true:

- **Promise 1.** Only the cabin, the office and the workshop read the recordings.
- **Promise 2.** Opening a trip gives all its parts, in the order they were recorded, or a rejection.
- **Promise 3.** Whatever opens as a trip was recorded by the cabin. Nobody else can write it, not even the workshop.

What is not a fault: many people write in the folder. A separate list keeps track of a **whole** trip going missing. The cabin closes each trip only once. Any rejection text will do: `open_trip` returns a list if it opens and a reason if it does not.

`trips.py`:

```python
# trips.py. IT HAS FAULTS ON PURPOSE: do not use it to protect anything.
import json
import os

from cryptography.exceptions import InvalidSignature, InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

USE = b"funicular/trip/v1"


def encrypt(key, trip, text):
    nonce = os.urandom(12)
    encrypted = AESGCM(key).encrypt(nonce, text.encode(), trip.encode())
    return {"nonce": nonce.hex(), "encrypted": encrypted.hex()}


def close_trip(key, private, trip, texts):
    parts = [encrypt(key, trip, text) for text in texts]
    record = json.dumps({"trip": trip, "parts": len(parts)})
    return {"record": record, "signature": private.sign(record.encode(), USE).hex(), "parts": parts}


def open_trip(key, public, trip, package):
    try:
        public.verify(bytes.fromhex(package["signature"]), package["record"].encode(), USE)
    except InvalidSignature:
        return "signature"
    record = json.loads(package["record"])
    if record["trip"] != trip:
        return "trip"
    texts = []
    for part in package["parts"]:
        nonce, encrypted = bytes.fromhex(part["nonce"]), bytes.fromhex(part["encrypted"])
        try:
            texts.append(AESGCM(key).decrypt(nonce, encrypted, trip.encode()).decode())
        except InvalidTag:
            return "does not open"
    return texts
```

`tests.py`, with the tests that already pass:

```python
import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from trips import open_trip, close_trip, encrypt


def check(name, expected, got):
    print("ok   " if got == expected else "FAIL ", name, "->", got)


def rejected(result):
    return isinstance(result, str)


key = os.urandom(32)
cabin = MLDSA65PrivateKey.generate()
public = cabin.public_key()
texts = ["departs", "brake 1", "brake 2", "arrives"]
package = close_trip(key, cabin, "trip-52", texts)
check("the whole trip", texts, open_trip(key, public, "trip-52", package))
check("asked for as another trip", True, rejected(open_trip(key, public, "trip-53", package)))
```

1. **Read the program.** It has more than one fault, and we are not telling you how many. For each one: which line causes it or what is missing, which promise it breaks and what someone would do to take advantage of it without guessing any key. Look at who holds each one. Also name one good decision and what it prevents.
2. **The test that has to fail.** Before touching `trips.py`, write a test for each fault, with its control. Write down what a well-made program would give and what you think this one gives.
3. **Fix and check.** Before fixing, write a plan: which change fixes which test. Then run, fix and run again. How many changes did it take? What does it not show that all of them pass now?
4. **Choose tools.** The funicular asks for three more things. **(a)** A brake sensor tells the cabin, several times per second, whether the brake is on. Both devices belong to the funicular. Nobody may be able to make up a message or repeat an old one. **(b)** The website says whether there is service today. The hotels in the area want to check that the notice comes from the funicular. **(c)** Thirty operators log in to the system with a password. If someone copies the table, they must not be able to read the passwords. For each one: who it is against, which tool you use, who holds each key if there is one and what is left unprotected.
5. **Predict two exposed keys.** The program has already been fixed. There are two keys to look after: `key`, which all three hold, and the private key the cabin signs with. Before reading “To compare”, write what each thing gives and why, if someone who can get into the folder got: **(a)** only `key`, and wants to read trip 52; **(b)** only `key`, and puts together a false trip 52; **(c)** only the cabin's private key, and puts together a false one with texts they make up; **(d)** both, and puts together a false one. Then the cabin changes its key pair and the office puts in the new public key **instead of** the old one. What does **(e)** the false one from (d) give? And **(f)** the genuine trip 52, recorded earlier? Say what you would do about (f).
6. **Two earlier stages.** **(a)** From *Logic and discrete mathematics*: with the fixed program this holds: “if someone changed a part, opening gives a rejection”. Nobody copied any key. Trip 60 opens. Trip 61 gives a rejection. What can be concluded about each of them, on whether someone changed a part? **(b)** From *Introduction to security*: the workshop needs only what the brakes say, and with `key` it hears everything said in the cabin. Which principle is not met, what would you change and with which test would you show that the permission is exactly the right size?

### To compare (B2)

**Fact for question 5.** This is the output of the program below, with `trips.py` already fixed:

```python
import os

from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey

from trips import open_trip, close_trip

key, made_up = os.urandom(32), os.urandom(32)
cabin, own, new_cabin = (MLDSA65PrivateKey.generate() for _ in range(3))
public = cabin.public_key()
good = close_trip(key, cabin, "trip-52", ["departs", "arrives"])

print("a. reads with the encryption key:", open_trip(key, public, "trip-52", good))
false_one = close_trip(key, own, "trip-52", ["all fine"])
print("b. false, with only the encryption key:", open_trip(key, public, "trip-52", false_one))
false_one = close_trip(made_up, cabin, "trip-52", ["all fine"])
print("c. false, with only the signing key:", open_trip(key, public, "trip-52", false_one))
false_one = close_trip(key, cabin, "trip-52", ["all fine"])
print("d. false, with both:", open_trip(key, public, "trip-52", false_one))
new = new_cabin.public_key()
print("e. the same false one, with the new public key:", open_trip(key, new, "trip-52", false_one))
print("f. the good trip, with the new public key:", open_trip(key, new, "trip-52", good))
```

```text
a. reads with the encryption key: ['departs', 'arrives']
b. false, with only the encryption key: signature
c. false, with only the signing key: does not open
d. false, with both: ['all fine']
e. the same false one, with the new public key: signature
f. the good trip, with the new public key: signature
```

Were you right? Explain the match or the difference, and what this output does not show. **Write it before you read on.**

- **Read the program.** There are three, and all three come from the same thing: the signed record says nothing about the content. **One:** the record carries how many parts there are, and `open_trip` does not look at it. Someone deletes the last one and the trip opens without it. **Two:** the associated data is only the trip, so each part is valid in any place. Someone swaps two of them. Both break promise 2, and neither needs a key. Counting them as one is fine. **Three:** the signature covers the trip's name and the count, not the parts. The workshop has `key`: it encrypts a new part and leaves the genuine record. AES-GCM says it was written by someone with the key, and there are three of those. It breaks 3. Good decisions: a random nonce per part; the trip as associated data, taken from what is asked for; the public key does not come in the package; or a rejection that does not hand over the parts that did open. Classes 4, 5 and 11.
- **The test that has to fail.** One possible test for each:

  ```python
  p = package["parts"]
  without_last = dict(package, parts=p[:-1])
  check("the last part is missing", True, rejected(open_trip(key, public, "trip-52", without_last)))

  other_order = dict(package, parts=[p[0], p[2], p[1], p[3]])
  check("two parts swapped", True, rejected(open_trip(key, public, "trip-52", other_order)))

  another = encrypt(key, "trip-52", "brake not used")
  from_workshop = dict(package, parts=[p[0], another, p[2], p[3]])
  check("a part written by the workshop", True, rejected(open_trip(key, public, "trip-52", from_workshop)))
  ```

  ```text
  FAIL  the last part is missing -> False
  FAIL  two parts swapped -> False
  FAIL  a part written by the workshop -> False
  ```

  The control is the whole trip, which was already there. A changed byte is no use for seeing these faults: AES-GCM rejects it today. If you tried removing the last part and changing the order **at the same time**, separate them: with both together you do not know which one is noticed. Classes 5 and 15.
- **Fix and check.** **One** change is enough: that the signed record carries the hash of all the parts, in order.

  ```python
  import hashlib


  def fingerprint(parts):
      return hashlib.sha256(json.dumps(parts).encode()).hexdigest()


  # in close_trip, the record line becomes:
      record = json.dumps({"trip": trip, "fingerprint": fingerprint(parts)})

  # in open_trip, after checking the trip:
      if fingerprint(package["parts"]) != record["fingerprint"]:
          return "parts"
  ```

  With that, all three give `ok`. Another way is to put the place and the total in the associated data of each part. It fixes the first two, and not the third: the workshop has `key` and builds that data just as the cabin does. What separates the cabin from the workshop is the signature, so it has to cover the content. Signing each part with its trip, its place and the total also works. **It does not show** that the cabin recorded the truth, or who read a recording. Classes 3, 11 and 15.
- **Choose tools.** **(a)** A MAC, such as HMAC, with a key held by the sensor and the cabin, and a growing number inside what is authenticated. The cabin rejects one that has already gone by. A signature also works; here both devices have the same owner and the shared key is enough. It does not say that the brake is on: if the sensor fails, the false message goes out properly authenticated. Nor does it prevent someone from cutting off the messages: the cabin has to treat silence as a problem. **(b)** A signature, with the date inside, and no encryption: the notice is public. The hotels need the public key by another route. It does not warn if someone shows yesterday's notice, unless they look at the date. **(c)** A slow function made for passwords, such as Argon2id, with a salt per account. There is no key to open them: they can only be checked. It does not protect a password that is among the first on any list. Classes 1, 4, 7 and 11.
- **Predict two exposed keys.** **(a)** They read it: `key` is all that is needed to open the parts. **(b)** It is rejected because of the signature. **(c)** The signature passes and the parts do not open: they were encrypted with another key. With the private key alone they do not write new texts, but they can do harm: they remove or move genuine parts, sign a new record, and that opens. **(d)** With both, the false one passes. **(e)** With the new public key, it is rejected. **(f)** The genuine one is rejected too: it was signed with the old key. The earlier public key should not be deleted: it is kept separately, to check what is old, and it authorizes nothing new. But if the private key was copied, a recording that passes with the old public key no longer says who made it. What helps is whatever the office wrote down **before** the copy, for example the hash of each trip with the day it was received. Changing the signing key does not change `key` either: whoever has it goes on reading. **It does not show** which recordings were forged. Classes 11, 12 and 13.
- **Two earlier stages.** **(a)** About 60: nobody changed a part. If someone had, there would be a rejection, and there was none. About 61, nothing certain: it may have been a change, and also a damaged file, another key or the wrong public key. The rule does not say that a change is the only cause of a rejection. Logic, class 2. **(b)** That of **least privilege**. For example, encrypt the brake parts with one key and the voices with another, and give the workshop only the first. Both can be derived from a secret the workshop does not have. The test has two halves: the workshop opens the brake parts, and it is refused everything else. One half alone is not enough. Introduction to security, class 14.
