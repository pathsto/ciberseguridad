---
original: a8baf9306d5e
---
# What’s stored and what’s looked at

## The password isn’t stored

To compare, `pam_unix.so` needs something stored. It isn’t the password: it’s a **hash**, the result of a computation that can’t practically be undone. It’s in `/etc/shadow`, a file that ordinary accounts can’t read. Each account takes up one line, with its data separated by colons.

This one is invented, for an account called `aprendiz`:

```text
aprendiz:$y$j9T$W1vQn3ExampleSaltAbcd1$Zk7p…Qm4:20445:0:99999:7:::
```

The second field is the hash. In Debian 13, `$` signs separate its parts:

| Part | Here | What it’s for |
| --- | --- | --- |
| Method | `y` | Which computation was used: `y` is yescrypt |
| Parameters | `j9T` | How much work it takes |
| Salt | `W1vQn3ExampleSaltAbcd1` | A random value, belonging to this stored password only |
| Result | `Zk7p…Qm4` | What it has to come out as |

When someone types their password, the module repeats the computation with the same method, the same parameters and the same salt, and compares the results.

- The **salt** makes two identical passwords give different results. It isn’t a secret: it’s needed to repeat the computation.
- The **work** makes each try slow. At sign-in you hardly notice it. Whoever copies the file and wants to try millions does.

That’s why the file is looked after all the same: a slow hash delays someone who’s guessing, and an easy password still gets guessed.

## An expired account and a locked password

In that line, the eighth field is the **account expiration date**. It’s empty: it doesn’t expire. The `aprendiz` account belongs to an internship that’s ending, and Úrsula gives it a date that has already passed.

The rules file is the two-line one. What changes?

| Whoever signs in types | `auth` | `account` | Result | Line that decided |
| --- | --- | --- | --- | --- |
| The right password | yes | no | Rejected | The `account` one |
| A wrong one | no | isn’t asked | Rejected | The `auth` one |

A well-made program calls `auth` first and, if that goes well, `account`. PAM can’t force it to: if the program doesn’t ask the second question, nobody looks at the date. And if the `account` rule is missing from the file, PAM uses the ones for the service `other`, which is the fallback.

Expiring the account isn’t the same as **locking the password**. `usermod --lock` puts a `!` in front of the hash, and no password ever matches again. But the `account` rule doesn’t notice. If that person has another way of proving who they are, such as an SSH key, they may still get in.

## For you to complete

Now a list of three lines for the same program. A maintenance account is in a file of allowed accounts, which the invented module `pam_lista.so` looks at:

```text
1  auth     requisite  pam_lista.so
2  auth     required   pam_unix.so
3  account  required   pam_unix.so
```

Someone who’s **not** on the list tries to get in, and knows their right password. Line 1 says no. As it’s `requisite`, PAM stops, and line 2 never gets to ask for the password. What would change for that person if line 1 were `required`? Not the result. Complete the sentence before going on: with `required`, the program still ____, and then ____.

> **Source:** the parts of a hash, what the salt and the work are for, and that `$y$` is yescrypt, from [crypt(5)](https://manpages.debian.org/trixie/libcrypt-dev/crypt.5.en.html). The fields of the file and the difference between the account expiring and the password expiring, from [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html). What `--lock` does, and that closing the account also takes a date, from [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html). What `pam_unix.so` looks at in `account`, from [pam_unix(8)](https://man7.org/linux/man-pages/man8/pam_unix.8.html). All four are only linked. That a slow, salted hash is stored and not the password, adapted from the [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: translation, summary and our own example. The line, the accounts and `pam_lista.so` are invented.
