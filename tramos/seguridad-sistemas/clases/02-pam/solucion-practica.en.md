---
original: 29384d8b8dde
---
# A reference solution

The output is from the practice run on Debian 13 while building the lab’s container, with Linux-PAM 1.7.0 and pamtester 0.1.2. If yours says something else, yours is the one that counts: note it down and look for the cause.

## 1. The service

Whoever could write to that file would decide who gets in: changing one word is enough. In the practice one nothing would happen, and in the one for `login`, it would. That’s why those files belong to `root`.

## 2. The readings

**pam.d(5).** `required` rejects “but only after the remaining stacked modules (for this service and type) have been invoked”. `sufficient` stops if the module goes well “and no prior required module has failed”. In the form with square brackets, `required` and `requisite` differ in a single word: `default=bad` and `default=die`. `bad` notes the rejection; `die` notes it and stops.

**crypt(5).** The four parts are prefix, options, salt and hash. The page recommends yescrypt for new hashes.

**Your line.** The eighth field is the account’s expiration date and it’s empty: it doesn’t expire. When you set the same password, the **salt** and the **result** change; the method and the parameters stay the same. Someone looking at the two hashes can’t tell that the password is the same.

## 3. Three cases

| Case | Do they get in? | Line that decides | What it answered |
| --- | --- | --- | --- |
| 1. Right password | Yes | The end of the list | `successfully authenticated` and `account management done.` |
| 2. Wrong password | No | 1 | `Authentication failure` |
| 3. Expired account, right password | No | 2 | `successfully authenticated` and then `User account has expired` |
| 4. Expired account, wrong password | No | 1 | `Authentication failure` |

In case 1 both rules say yes and neither stops. If you wrote “lines 1 and 2”, it’s the same idea.

Case 3 is Bruno’s: PAM answered yes to the first question and stopped at the second. With `authenticate` on its own, `pamtester` says `successfully authenticated` and ends well. A program that forgets about `account` would let an expired account in.

**What this doesn’t prove:** that `login` or `sshd` reject that account. They have other files.

## 4. Three failures

**Two failures and the right one:** they get in. Before, there are two lines noted and afterwards, none. Line 5, the `account` one for `pam_faillock.so`, cleared them.

| Case | Do they get in? | Line that decides | What it answered |
| --- | --- | --- | --- |
| 5. Third wrong one in a row | No | 3 | `Permission denied` |
| 6. After that, the right one | No | 1 | `The account is locked due to 3 failed logins.` and `Authentication failure` |
| 7. After that, another wrong one | No | 1 | The same as in case 6 |

- **The lock starts with the third failure**, and it shows on the fourth attempt. The manual’s sentence, “more than deny”, suggests that a fourth failure would be needed. The program compares with “greater than or equal to”: what you observed is what counts.
- The message changes because the line that decides changes. In case 5, line 3 stops with a rule that doesn’t return a reason of its own. In case 6, what’s left is line 1’s answer.
- After case 7 there are still three failures noted. With the account locked, no more are added.
- **With `requisite`** the notice appears and the password isn’t asked for: line 1 stops. The result is the same. It saves typing a password that’s not going to work. The manual warns about the cost: both the lock notice and the early stop let people see which accounts exist.
- **Releasing** doesn’t touch the password: it only clears the failures.

**What this doesn’t prove:** that it’s released on its own after ten minutes, if you didn’t wait. In the lab’s test it was checked with three seconds instead of 600.

## 5. The first two, the other way round

| Case | Do they get in? | Line that decides | What it answered |
| --- | --- | --- | --- |
| 8. Wrong password, no failures | No | 3 | `Permission denied` |
| 9. Up to three failures, and another wrong one | No | 2 | The lock notice and `Authentication failure` |
| 10. After that, the right one | **Yes** | 1 | `successfully authenticated` and `account management done.` |

The numbers are those of the changed file: line 1 is `pam_unix.so` and line 2, `preauth`.

Case 10 shows the problem. Line 1 accepts and stops: the line that looks at the lock isn’t consulted. Then the `account` line clears the three failures and there isn’t even a trace left. With only cases 8 and 9 you’d have seen failures being noted, a notice about a locked account and rejections: it seemed to work.

The lock stops working against precisely the person who’s trying passwords. They can keep trying: when they hit the right one, they get in.

`check.sh` flags three cases, the ones with three failures and the right password before the release. With the original file, none.

## 6. The draft

| Case | Do they get in? | Line that decides |
| --- | --- | --- |
| Right password | Yes | 2 |
| **Wrong password** | **Yes** | The end of the list |
| Expired account, right password | No | 3 |
| Expired account, wrong password | No | 3 |
| Many wrong ones and the right one | Yes: nobody takes notes | 2 |

**The wrong password gets in.** Line 1 doesn’t look at the password: it answers that the account isn’t locked, and that’s a yes. The no from line 2 is passed over, because it’s `sufficient`. The list ends with a yes and no rejection.

- **a. Unsupported.** Getting in with the right password is true and doesn’t show that the rules work: any other password got in too. Testing a wrong one was missing. If you marked it “wrong” for that reason, that’s fine: the conclusion is false.
- **b. Wrong.** Noting the failures is missing, and so is rejecting. The second is more serious.
- **c. Correct.** Line 3 looks at the date after `auth`, whatever the reason it said yes.

**The corrected file.** The most direct one is `servicios/2-con-bloqueo`. Any other that meets the request is fine:

- Without `pam_deny.so`: line 3 already stops whenever the password fails. It’s less safe if something changes later.
- With `requisite` on the first line.
- Without `deny` or `unlock_time`: the default values are the same.

**Corrections that aren’t enough:**

- Adding only `auth required pam_deny.so` at the end: the wrong password no longer gets in, and still nothing is noted. `check.sh` flags three cases.
- Adding only the `authfail` line: it rejects and locks, and what’s missing is for a good sign-in to clear the failures. `check.sh` flags one, the case with failures that aren’t in a row.
- Changing `sufficient` to `required` on line 2 and leaving `authfail` below it: `[default=die]` rejects the right password too.

**What this doesn’t prove:** `check.sh` looks at ten cases on paper. It doesn’t test whether the file has the right permissions, or what the computer’s other services do.

## 7. Cleaning up

The `diff` shows nothing: the folder has the same files as at the start. It doesn’t compare their contents. If you edited another file by mistake, go back to the snapshot.
