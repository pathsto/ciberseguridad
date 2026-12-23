---
original: d9d223cde36b
---
# A service of your own and its table of cases

The practice adds up to 158 minutes in seven parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the manual pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account on any site.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **Virtual machine:** one of your own, with Debian 13 and `sudo`. You do everything.
- **Container:** the one in the lab’s README, with the same commands. Everything is erased when you leave: keep your notes outside and, if you closed it, repeat steps 3 to 5 of part 1 when you come back.
- **Without installing anything:** you write the same tables and predictions and compare them with the listings at the end. Next to each result, write “read”, not “ran”.

Don’t open the listings before writing your prediction. The other two routes don’t need them.

**What gets touched.** You’re going to create a single file in `/etc/pam.d/`, with a name no program uses, and an invented account. **Don’t change any other file in that folder**: `common-auth`, `login`, `sudo` and `sshd` decide how you get in. Don’t do this on a computer someone else uses.

## 1. A service nobody uses (25 min)

1. With the virtual machine off, take a snapshot. In the container there’s no need.
2. Get the lab. For the container, or to use `check.py` without installing anything, download and unzip [this file](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip), go into `tramos/seguridad-sistemas/labs/02-reglas-de-ingreso` and follow the README. In the virtual machine:

   ```sh
   sudo apt install pamtester wget unzip
   wget https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip
   unzip -q main.zip
   cd ciberseguridad-main/tramos/seguridad-sistemas/labs/02-reglas-de-ingreso
   ```

   `pamtester` is a small program that plays the part of “the program that lets people in”: it asks PAM and shows the answer. It doesn’t open any session.
3. Note down how the folder is now: `ls /etc/pam.d > ~/antes.txt`.
4. Create the invented account `ensayo`:

   ```sh
   sudo useradd --no-create-home --shell /usr/sbin/nologin ensayo
   sudo passwd ensayo
   ```

   The first command creates it without a folder of its own and with `nologin` instead of a terminal: even if someone guesses the password, it doesn’t open a command session. The second gives it a password. Make up a long one that you don’t use anywhere. Nothing shows as you type it: that’s normal.
5. Look at the first file with `cat -n servicios/1-basico`, which numbers the lines, and copy it as the practice service:

   ```sh
   sudo cp servicios/1-basico /etc/pam.d/practica-pam
   ls -l /etc/pam.d/practica-pam
   ```

   It has to belong to `root`, and the other accounts mustn’t be able to write to it. What could someone do if they could?
6. If something goes wrong, `sudo rm /etc/pam.d/practica-pam` leaves the folder as it was. Write that in your record.

**To pick up again:** save your record and the password for `ensayo`.

## 2. Two readings (25 min)

1. In [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html), read from “For the simple (historical) syntax” to `optional`. The *stack* is the list of rules of one type. Answer:
   - Which words say that `required` doesn’t stop straight away?
   - What condition does the page set for `sufficient` to stop?
   - Further down is the equivalence between each word and its form with square brackets. How do the ones for `required` and `requisite` differ?
2. In [crypt(5)](https://manpages.debian.org/trixie/libcrypt-dev/crypt.5.en.html), read the first three paragraphs of “FORMAT OF HASHED PASSPHRASES” and the “yescrypt” section. Answer:
   - What are the four parts, in order?
   - What does the page say about using yescrypt for new passwords?
3. Look at your account’s line:

   ```sh
   sudo getent shadow ensayo
   ```

   Mark the method, parameters, salt and result. What’s the eighth field and what value does it have?
4. **The prediction.** You’re going to give `ensayo` **the same** password again, with `sudo passwd ensayo`. Which parts of the hash will change? Do it and compare.

Without installing: **listing A**.

Don’t copy that line into your submission. It belongs to an invented account, and it’s a good habit to get into.

**To pick up again:** save the answers, without the hash.

## 3. Three cases (25 min)

`pamtester` takes the service, the account and what to ask. `authenticate` goes through the `auth` rules, and `acct_mgmt`, the `account` ones. If the first fails, it doesn’t do the second:

```sh
sudo pamtester practica-pam ensayo authenticate acct_mgmt
```

It needs `sudo` because `/etc/shadow` has to be read.

1. **The table, before testing.** With `servicios/1-basico` in view, fill in the first three columns:

   | Case | Do they get in? | Line that decides | What it answered | Does it match? |
   | --- | --- | --- | --- | --- |
   | 1. Right password | | | | |
   | 2. Wrong password | | | | |
   | 3. Expired account, right password | | | | |
   | 4. Expired account, wrong password | | | | |

2. Test cases 1 and 2. They get in only if both lines appear, `successfully authenticated` and `account management done.`. Copy the exact message for each case.
3. Expire the account and look at how it ended up. `1` is 2 January 1970, a date that has already passed:

   ```sh
   sudo usermod --expiredate 1 ensayo
   sudo chage -l ensayo
   ```

4. Test cases 3 and 4. In case 3, which questions did PAM answer yes to, and at which one did it stop?
5. Repeat case 3 without the second question: `sudo pamtester practica-pam ensayo authenticate`. What could happen with a program that forgets to ask it?
6. Take the date off with `sudo usermod --expiredate '' ensayo` and check that it gets in again.

If you misspell the service’s name, `pamtester` doesn’t warn you: PAM uses the rules in `/etc/pam.d/other` and you may be testing something else. If a result looks odd, check the name first.

Without installing: **listing B**.

**To pick up again:** save the full table.

## 4. Three failures (35 min)

1. Put the second file in place and look at its lines:

   ```sh
   sudo cp servicios/2-con-bloqueo /etc/pam.d/practica-pam
   cat -n /etc/pam.d/practica-pam
   ```

2. Read the sentence in “DESCRIPTION” in [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html) that begins with “This module maintains”. It says “more than deny”. According to that sentence, with `deny=3`, does the right password get in after three failures? Write it down.
3. This command shows an account’s noted failures. Each one that counts ends in `V`, for valid:

   ```sh
   sudo faillock --user ensayo
   ```

4. **Two failures.** Predict and then test, in this order: two wrong passwords, the noted failures, the right password, the noted failures. Which line cleared them?
5. **Three failures.** Add these cases to your table, with prediction and line, and test them one after another, in less than ten minutes:

   | Case | Do they get in? | Line that decides | What it answered | Does it match? |
   | --- | --- | --- | --- | --- |
   | 5. Third wrong password in a row | | | | |
   | 6. After those three failures, the right one | | | | |
   | 7. After that, another wrong one | | | | |

   Compare the messages for 5 and 6. How many failures are noted after case 7? Was the manual’s sentence right?
6. **`requisite`.** With the account still locked, open the file with `sudo nano /etc/pam.d/practica-pam` and change `required` to `requisite` on line 1. Predict what will be different on the screen and test it. If the lock notice doesn’t appear, the ten minutes are already up: fail three more times and repeat the test. Then copy `servicios/2-con-bloqueo` again.
7. **Releasing.** It’s released on its own ten minutes after the last failure. By hand:

   ```sh
   sudo faillock --user ensayo --reset
   ```

   Check that they get in. Did the password have to be changed?

Don’t run `acct_mgmt` on its own in this part. Line 5 clears the failures without looking at whether there was a right password before, and it’ll change your count.

Without installing: **listing C**.

**To pick up again:** save the table. Leave the account released.

## 5. The first two, the other way round (18 min)

1. Edit the service and put line 2, the `pam_unix.so` one, above line 1. Change nothing else. Check it with `cat -n`.
2. **The prediction.** Number the lines as they are now:

   | Case | Do they get in? | Line that decides | What it answered | Does it match? |
   | --- | --- | --- | --- | --- |
   | 8. Wrong password, no failures | | | | |
   | 9. Two more wrong ones, and another after those three failures | | | | |
   | 10. After that, the right one | | | | |

3. Test them in order and look at the noted failures after case 9 and after case 10.
4. Which of the three shows the problem? If you’d only tested the other two, what would you have believed? Who does the lock stop working against?
5. `check.sh` reads your file and follows the rules on paper, without running any module. Predict whether it’ll flag anything and run `bash check.sh`. Then copy `servicios/2-con-bloqueo` again and run it once more.

Without installing: **listing D**.

**To pick up again:** save the table. Leave `servicios/2-con-bloqueo` in place and the account released.

## 6. The draft (25 min)

**No help.** Don’t run anything until point 4.

Úrsula was sent this file for the furnace computer. It’s in `servicios/borrador`:

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  account  required       pam_unix.so
```

Whoever wrote it left three sentences:

- **a.** “I tried my password and got in: the sign-in rules work.”
- **b.** “The only thing missing is for the failures to be noted.”
- **c.** “If the program asks both questions, an expired account doesn’t get in, whatever they type.”

1. Make your own table of cases. Decide which ones are needed: I’m not giving them to you.
2. Write your verdict on each sentence: correct, wrong or unsupported, and which line shows it.
3. Write the corrected file on paper. **The request:** the right password gets in and a wrong one doesn’t; an expired account doesn’t get in; three failures within 15 minutes lock it for ten minutes, and then it’s released on its own; a good sign-in clears the earlier failures.
4. In the virtual machine or in the container, copy the draft as the practice service and test the cases in your table. **Don’t copy it under any other name.** Then put your corrected version in place, run `bash check.sh` and repeat the tests with `pamtester`.

If `check.sh` prints `REVISAR` (“check this”), the line says which case fails: follow it line by line in your file. If it says it can’t evaluate the file, it names the line.

Without installing: do points 1 to 3 and compare with **listing E**. If you have Python 3, `python3 check.py myfile` checks your version on any system.

## 7. Leaving everything as it was (5 min)

```sh
sudo rm /etc/pam.d/practica-pam
sudo faillock --user ensayo --reset
sudo userdel ensayo
ls /etc/pam.d | diff ~/antes.txt -
```

The last one shouldn’t show anything. Do this too if you stop the practice and don’t plan to come back: `ensayo` is an account with a password. In the container, `exit` is enough.

## What you submit

- your route;
- the answers from part 2, without any hash;
- the table of the ten cases, with what you predicted, what you observed and the line that decided;
- on which attempt it locked, what changed with `requisite` and how it’s released;
- what the change of order let through;
- your table from part 6, the verdict on the three sentences and your corrected file;
- for one of your answers, something your evidence doesn’t prove.

## Saved listings

They come from the practice run on Debian 13 while building the lab’s container, on 23 December 2026, with Linux-PAM 1.7.0. The account and its password are invented. The password came from a file: that’s why the message sits right after `Password:`. In your terminal it goes on the next line.

**Listing A.** The line for `ensayo`, and again after setting the same password:

```text
ensayo:$y$j9T$NlXh0wRg3.lCQ9yPqcFxO/$qa33hVNyns4ELVnrH9hEt5V1BmcJIdiNW879/Waf3OB:20810:0:99999:7:::
ensayo:$y$j9T$KBulgK9XuTwRa5JUqFSzi/$eGJXpG6jG4kiYBe5nXpYjtOo9p1mla81iSLHeNpQwE/:20810:0:99999:7:::
```

**Listing B.** The four cases use the same command. Right and wrong:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Authentication failure
```

After expiring the account, cut short:

```text
$ sudo chage -l ensayo
Account expires                                         : Jan 02, 1970
```

With the account expired: the right one, a wrong one, and the right one without the second question:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
Your account has expired; please contact your system administrator.
pamtester: User account has expired

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Authentication failure

$ sudo pamtester practica-pam ensayo authenticate
Password: pamtester: successfully authenticated
```

**Listing C.** Two wrong ones, the failures and the right one. At the end of this round there were no failures noted:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:53:32 SVC   practica-pam                                         V
2026-12-23 19:53:34 SVC   practica-pam                                         V
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
```

The third wrong one in a row, the failures, the right one and another wrong one:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:53:37 SVC   practica-pam                                         V
2026-12-23 19:53:39 SVC   practica-pam                                         V
2026-12-23 19:53:41 SVC   practica-pam                                         V

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
Password: pamtester: Authentication failure

$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
Password: pamtester: Authentication failure
```

After that last one the same three were still noted. With `requisite` on line 1, the right one; and after releasing, once more with the original file:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
The account is locked due to 3 failed logins.
(10 minutes left to unlock)
pamtester: Authentication failure

$ sudo faillock --user ensayo --reset
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
```

**Listing D.** With the first two the other way round, a wrong one. After two more, the failures and one more wrong one:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: Permission denied

$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
2026-12-23 19:54:06 SVC   practica-pam                                         V
2026-12-23 19:54:08 SVC   practica-pam                                         V
2026-12-23 19:54:10 SVC   practica-pam                                         V
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: The account is locked due to 3 failed logins.
(10 minutes left to unlock)
pamtester: Authentication failure
```

The right one, and the failures:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
```

`check.sh` with that file, only the flagged lines (`REVISAR` means “check this”, and “tenía que quedar afuera”, “should have stayed out”):

```text
$ bash check.sh
REVISAR  tres fallos y la correcta al minuto: tenía que quedar afuera
REVISAR  tres fallos y la correcta a los 9 minutos: tenía que quedar afuera
REVISAR  tres fallos repartidos en 12 minutos y la correcta: tenía que quedar afuera

3 para revisar.
```

**Listing E.** The draft, with a **wrong** password, and the failures noted afterwards:

```text
$ sudo pamtester practica-pam ensayo authenticate acct_mgmt
Password: pamtester: successfully authenticated
pamtester: account management done.
$ sudo faillock --user ensayo
ensayo:
When                Type  Source                                           Valid
```

`check.sh` with the draft, only the flagged lines:

```text
$ bash check.sh
REVISAR  una contraseña incorrecta: tenía que quedar afuera
REVISAR  tres fallos y la correcta al minuto: tenía que quedar afuera
REVISAR  tres fallos y la correcta a los 9 minutos: tenía que quedar afuera
REVISAR  tres fallos repartidos en 12 minutos y la correcta: tenía que quedar afuera

4 para revisar.
```
