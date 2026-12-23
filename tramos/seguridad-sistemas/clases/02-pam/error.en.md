---
original: e4226fd6ad46
---
# The guide for the furnace service

Fictional case. Úrsula asked an assistant for a short guide to move the file from the practice to the furnace’s new service. This is the file:

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=3 unlock_time=600
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  required       pam_unix.so
```

The guide was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each one, decide whether it’s correct. For the wrong ones, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the practice and what you expect it to give. For the correct ones, what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for the furnace service**
>
> 1. With the account expired, the right password passes the `auth` rules and is kept out at line 6.
> 2. Even if line 2 is written before line 1, a wrong password is still rejected.
> 3. You can take out line 3: line 1 already has `deny=3` and locks all the same.
> 4. If line 1 becomes `requisite`, a locked account is no longer asked for the password.
> 5. When someone leaves, lock their password with `usermod --lock`: that closes their account.
> 6. Two accounts with the same password can have different hashes in `/etc/shadow`.
> 7. A good sign-in clears the noted failures.
> 8. To test the lock, fail four times: if the fourth is rejected, it works.
> 9. Someone who doesn’t know an account’s password can leave it locked for ten minutes.

Whoever sets up the service will follow the guide to the letter: whatever you don’t correct, they’ll do.
