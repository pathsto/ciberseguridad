---
original: 4ad032cc7337
---
# Close, cut off and only then delete

## What expiring doesn't do

Expiring an account closes the ways in. It leaves three things as they were:

- **What's already inside.** Expiry is looked at on the way in. An open session keeps answering and that account's programs keep running. In this class's test, an SSH session answered as usual after the account expired. To cut it off you have to end its processes: `sudo pkill -KILL -u name` ends all of that account's.
- **Root.** Whoever administers the machine can run a command as any account without going through the entrance, with `sudo runuser -u name -- command`. Closing an account stops whoever used it, not whoever is already root.
- **The files.** They stay where they are, with the same owner.

Nor does it look at what the account was for. If a machine comes in every night with a key to leave a backup, expiring its account cuts off the backup. Before closing, ask what will stop working.

## A file stores a number

A file's inode doesn't say `nahuel`: it says the UID. When `ls -l` shows a name, it looks it up in the list of accounts. If the account is deleted, it doesn't find it and shows the bare number. That's a file **without an owner**.

The risk isn't that it looks ugly. The number is free again, and the system may give it to the next account created. That person becomes the owner of the previous one's files, with everything an owner can do, and nobody decided it.

You look for the files **before** deleting, while the name still exists:

```sh
sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
```

`find` goes through the folders starting from `/`. `-path /proc -prune` skips `/proc`, which holds processes rather than stored files. `-user prueba` picks that account's, and `-printf` shows the UID, the name and the path. After deleting it, `-user prueba` no longer works, because that name doesn't exist: what's left is `-nouser`, which finds all the ones without an owner, whoever they belonged to.

With the result you decide, file by file: it goes to someone else with `chown`, it's stored elsewhere or it's deleted.

## The order for removing someone

1. **Ask** what uses that account and who answers for it now.
2. **Close**: lock the password and expire the account, with `sudo usermod -L -e 1 name`.
3. **Cut off** what was left open.
4. **Look for** its files and scheduled tasks, and decide what happens to each one.
5. **Delete**, if it's appropriate. It can wait: a closed account does no harm, and closing can be undone. Deleting can't be fully undone, because a new account with the same name brings back neither the password nor the groups.

Steps 2 and 3 are for today. Step 5 can wait weeks.

## To take away

- Each account has someone who answers for it and a reason that holds today.
- The password and the account are looked at with two different commands, because they're two states.
- Expiring closes the entrance. What was already inside is cut off separately.
- Files store a number: you look for them before deleting the account.

> **Source:** what `userdel` does and that files outside the home folder have to be searched for by hand, from [userdel(8)](https://manpages.debian.org/trixie/passwd/userdel.8.en.html); `-user`, `-nouser` and `-printf`, from [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); `-L` and `-e`, from [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html). They're only linked. The open session, `runuser` and the reused UID come from our own tests on Debian 13. The case is our own.
