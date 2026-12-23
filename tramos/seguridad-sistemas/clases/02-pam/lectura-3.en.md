---
original: a5813a2be3a0
---
# Counting failures

## Three failures, then wait

With the two-line file, someone can try passwords all day long. Úrsula wants the account to be locked for ten minutes after three failures. That’s what `pam_faillock.so` is for: it keeps each account’s failures in a file, in `/run/faillock/` by default.

It doesn’t check passwords: it looks at the count and takes notes. That’s why it appears more than once, and each time you have to tell it which role it plays:

| Role | Where it goes | What it does | What it answers |
| --- | --- | --- | --- |
| `preauth` | Before asking for the password | Looks at whether the account is locked | No, if it’s locked; yes, if it isn’t |
| `authfail` | After a wrong password | Notes the failure. If the account was already locked, it notes no more | It doesn’t matter: the rule stops anyway |
| In `account` | After a good sign-in | Clears the noted failures | Yes |

## The whole file

```text
1  auth     required       pam_faillock.so preauth deny=3 unlock_time=600
2  auth     sufficient     pam_unix.so
3  auth     [default=die]  pam_faillock.so authfail deny=3 unlock_time=600
4  auth     required       pam_deny.so
5  account  required       pam_faillock.so
6  account  required       pam_unix.so
```

The line numbers don’t go in the file. What’s new:

- `deny=3` is how many failures lock the account. `unlock_time=600` is the number of seconds until it’s released on its own, counted from the last failure. By default, a failure counts for 15 minutes.
- `[default=die]` is the other way to write a control: what to do with each answer goes in square brackets. `default` is every answer that isn’t named, and `die` is reject and stop. In other words: whatever it answers, it ends here. If a rule like this stops, it’s the one that decided, unless there was already a rejection noted.
- `pam_deny.so` always says no. It closes the list in case someone changes the lines above.

## Two walkthroughs

**Wrong password, no failures noted.** Line 1 says yes and PAM carries on. Line 2 says no: it’s `sufficient`, so PAM carries on as if nothing had happened. Line 3 notes a failure, rejects and stops. Line **3** decided.

**Right password, no failures noted.** Line 1 says yes. Line 2 says yes, there are no rejections, and it stops. On to `account`: line 5 clears the failures, line 6 looks at the date. They’re in.

The walkthrough that matters most is missing: the account has three failures and the **right** password arrives. Follow it yourself, line by line, before the check. What does line 1 note? Can line 2 stop?

## What it costs and what it doesn’t cover

- **Anyone who knows an account’s name can lock it** by failing three times. That’s why it’s better for it to be released on its own, and why the module doesn’t lock `root` unless it’s told to.
- **It works for the services that have these lines.** Another service on the same computer, with another file, knows nothing about it.
- **It doesn’t stop someone who copied the hashes.** That person tries on their own machine, where nobody’s counting.

The manual page advises putting the values in `/etc/security/faillock.conf` and not on each line. In the practice they go on the line so as not to touch a file that all the services share.

## To take away

- `auth` asks who it is; `account`, whether that account can get in now. A right password answers only the first.
- Order decides. A rule that stops cancels out the ones after it.
- A rule that says yes counts as a yes, even if it never looked at the password.
- Testing that the right person gets in isn’t enough: you also have to test whoever has to stay out.

> **Source:** the roles of `pam_faillock.so`, where they go and the advice about `faillock.conf`, from [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html). The default values, from [faillock.conf(5)](https://man7.org/linux/man-pages/man5/faillock.conf.5.html). What `[default=die]` means, from [pam.d(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.d.5.en.html). What each role answers, from the code of [Linux-PAM 1.7.0](https://github.com/linux-pam/linux-pam/blob/v1.7.0/modules/pam_faillock/pam_faillock.c), the version in Debian 13. All of them are only linked. The case is invented.
