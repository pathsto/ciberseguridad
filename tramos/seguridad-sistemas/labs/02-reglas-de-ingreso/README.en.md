---
original: 32009fef7fbc
---
# The rules of a sign-in: PAM

Fictional case. A bell foundry has a computer that records the furnace temperature. Here you test which rules let someone in and which don’t, with a practice service that no program uses and an invented account, `ensayo`.

You need Debian 13 with `sudo`: a virtual machine of your own or the container below. Without either of them, the class includes the saved output.

The programs’ own messages are in Spanish: `bien` means the case is fine, `REVISAR` means check it, and `Todo coincide` means everything matches. PAM’s messages are in English.

## The files

| File | What it is |
| --- | --- |
| `servicios/1-basico` | Two rules: the password and the account’s date |
| `servicios/2-con-bloqueo` | The same, with a lock after three failures |
| `servicios/borrador` | The one to review in part 6. Don’t use it in any real service |
| `check.py` and `check.sh` | They read your service file and say in which cases it doesn’t meet the request |

`probar.py`, `probar.sh` and `en-debian.sh` are for whoever maintains the class, and they solve the practice: don’t open them before you finish.

## With a container

It’s a throwaway Debian 13. With Docker installed, from this folder:

```sh
docker build -q -t pam-practica .
docker run --rm -it --network none pam-practica
```

The first takes a few minutes, because building the image runs the whole practice to check that it works. `-q` keeps it from showing the answers. The second opens a terminal already in the lab’s folder, with no network. In there you’re `root` and `sudo` is installed, so the class’s commands are typed the same way. When you leave with `exit`, everything is erased.

## What check.sh does

```sh
bash check.sh                      # reads /etc/pam.d/practica-pam
bash check.sh servicios/borrador   # reads another file
```

It only reads: it runs no modules, asks for no passwords and changes nothing. It follows your rules the way the PAM library does, in ten cases: right and wrong password, expired account, and failures at different times. More than one file meets the request, and it accepts them.

It only knows `pam_unix.so`, `pam_faillock.so`, `pam_deny.so` and `pam_permit.so`. With another module, with `@include` or with an option it doesn’t know, it says it can’t evaluate the file: that doesn’t mean it’s wrong. It assumes `/etc/security/faillock.conf` is as it comes in Debian, all commented out. A “Todo coincide” doesn’t replace testing with `pamtester`.

## If something fails

- **`pamtester: command not found`**: it isn’t installed. Use `sudo apt install pamtester`.
- **They get in when they shouldn’t, or the other way round**: look at the service’s name first. If it’s misspelt, PAM uses the rules in `/etc/pam.d/other`. It has to be `practica-pam`.
- **The right password is rejected**: the account may still be locked. Look with `sudo faillock --user ensayo` and release it with `sudo faillock --user ensayo --reset`. If it says the account has expired, run `sudo usermod --expiredate '' ensayo`.
- **`System error` or `Module is unknown`**: there’s a misspelt name in the file. `sudo journalctl -n 20` shows the reason in the virtual machine.
- **It takes a few seconds to say no**: that’s on purpose, to slow down someone who tries many.
- **You want to start again**: `sudo cp servicios/1-basico /etc/pam.d/practica-pam`, and release the account.

## To erase everything

```sh
sudo rm /etc/pam.d/practica-pam
sudo faillock --user ensayo --reset
sudo userdel ensayo
```

## Maintenance

- `bash probar.sh`, as a regular user and without `sudo`: tests `check.py` with files that are right, files that aren’t and files it can’t evaluate. On Linux it also compares each attempt with the real PAM library, in a temporary folder, with `pam_debug.so` in place of `pam_unix.so`.
- `docker build` runs `en-debian.sh`: the whole practice on Debian 13, with `pamtester`, the `ensayo` account and passwords. If anything changes, the image isn’t built.
