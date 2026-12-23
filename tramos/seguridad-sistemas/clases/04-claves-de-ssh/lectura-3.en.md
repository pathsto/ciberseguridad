---
original: de69c12bba17
---
# Closing the password without locking yourself out

To compare with your table from reading 2: with `command` alone, forwarding is possible, because it runs nothing. With `restrict`, it isn't. On 25 January 2027 the key has already expired, and it doesn't get in even to see the level.

## Two doors with the same key

Renata already gets in with her key. As long as the server still accepts passwords, the old way is open to everyone. In the `sshd` configuration there are **two** options that can ask for one:

- **`PasswordAuthentication`**: the client sends the password.
- **`KbdInteractiveAuthentication`**: the server asks questions and the client answers them. On Debian, those questions come from PAM, the part of the system that checks who gets in, and one of them can be the password.

Debian 13 installs the second one as `no`. On another machine it may be `yes`. We tried it on Debian 13, with a test account. At the top is what applies; then, a client that only offers `password`, and at the end, one that answers the questions and runs a command that says who got in (`adentro` means “inside”):

```text
passwordauthentication no
kbdinteractiveauthentication yes

renata@127.0.0.1: Permission denied (publickey,keyboard-interactive).

(renata@127.0.0.1) Password:
adentro: renata
```

The same password got in through the other door.

## What the file says and what applies

The configuration is in `/etc/ssh/sshd_config`. On Debian, that file starts by including the ones in `/etc/ssh/sshd_config.d/`. And for each option **the first value read applies**, not the last.

So if a file in that folder says `PasswordAuthentication yes`, writing `no` in the main one changes nothing. To avoid guessing, you ask the program:

```sh
sudo sshd -T | grep -E '^(password|kbdinteractive|pubkey)authentication'
```

**`sshd -T`** reads all the files and shows which value each option ends up with. It shows what the files say **now**. If there are rules for a user or an address, in blocks that start with `Match`, it doesn't apply them by itself: you have to tell it for whom, for example with `-C user=renata,host=home,addr=192.0.2.10`. The running server uses what it read when it started or when it was reloaded. That's why you also need to test from a client.

## Order matters

A mistake in this change can leave Renata locked out, kilometres away from the cabin. This is the order:

1. **Check that the key gets in**, on a new connection.
2. **Leave that session open.** Reloading the configuration doesn't cut the ones already there.
3. **Prepare the way back**: a copy of the configuration and something that puts it back by itself, in a few minutes, if it isn't cancelled.
4. **Change, look with `sshd -T` and reload.** On Debian, `sudo systemctl reload ssh` checks the files first: with a typing error, it doesn't reload.
5. **Test from another terminal**: with the key you have to get in, and a client that only offers a password has to be left out.
6. **Only then, cancel the way back** and close the old session.

The open session is there for repairs. It proves nothing about the change: it got in before.

When testing on a real server, allow for something else. Debian 13's `sshd` stops answering for a while to an address that fails several times in a row. If after several attempts it doesn't answer, wait a few minutes before touching anything.

## Withdrawing a key

Withdrawing means deleting its line from `authorized_keys`. There's no need to reload: the file is read at every entry. First you have to know **which one** to delete. Two lines can have the same comment, and the fingerprint tells them apart:

```sh
ssh-keygen -lf ~/.ssh/authorized_keys
```

And there's something missing. The key is checked **on getting in**. A session already open with that key stays open after the line is deleted. If someone else has the key, you also have to find their sessions and close them, and look at what they did while they were inside. If they had a full terminal, they may have added another key.

## Decide without help

Fictional case. An aquarium gets in over SSH to the computer that regulates the water. There are three lines in `authorized_keys`: the manager, a pump that sends the temperature and a company that finished its work last week. None of the three has options. The password is active. The manager is travelling and will make the changes remotely.

Before the check, write how each line would end up, in what order you'd make the changes and what you'd test to consider them done. The reading doesn't solve it.

## Take away

- In a connection both sides introduce themselves. The server's fingerprint is compared with one that arrived by another route.
- `command` limits what gets run; `restrict`, forwarding and the terminal; `expiry-time`, until when you get in. All three are needed.
- What applies isn't what you wrote: you look with `sshd -T` and test with a new client.
- Withdrawing a key stops it getting in again. It doesn't close what was already open.

> **Source:** what each option does, what Debian comes with, that the first value applies and how whoever fails is held back (`PerSourcePenalties`), from [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). What `-T` and `-t` do, from [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html). Only linked. What `reload` does, from the `ssh.service` file that Debian 13 installs. That withdrawing a key means deleting it from `authorized_keys`, from §9.2.1 of [The Debian Administrator's Handbook](https://debian-handbook.info/browse/en-US/stable/sect.remote-login.html), by Raphaël Hertzog and Roland Mas, CC BY-SA 3.0. That open sessions carry on after reloading and after deleting the line is something we checked in this class's lab. The output is from a test with Debian 13's OpenSSH in a container, on 23 December 2026. The cases and the order of the steps are our own.
