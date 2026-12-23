---
original: a8725f47e543
---
# The guide for removing people

Fictional case. Irupé asked an assistant for a guide to removing accounts on the nursery's machines, all running Debian 13. The guide was written for this class. It's tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it's correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Guide for removing people**
>
> 1. If `passwd -S` shows an `L`, the password is locked; you still have to check whether the account has another way in.
> 2. If `passwd -S` shows a `P`, the account may still be closed: `chage -l` is what says so.
> 3. With `sudo usermod -e 1 name` the person is out right away, even if they left a session open.
> 4. If someone works until Friday the 12th, the date that goes in `chage -E` is Friday the 12th.
> 5. Changing the shell to `nologin` isn't the same as closing the account.
> 6. You look for an account's files before deleting it, because afterwards `find -user` no longer recognises the name.
> 7. The files left by a deleted account don't pass into the hands of any account created afterwards.
> 8. Showing only UIDs from 1000 up may hide a service's account.
> 9. If an account is locked and expired, both things have to be undone for the person to get back in with their password.

Whoever removes people will follow the guide to the letter: what you don't correct, they'll do.
