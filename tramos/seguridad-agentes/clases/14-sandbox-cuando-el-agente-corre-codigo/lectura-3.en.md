---
original: 90c741e98a35
---
# What's left after the enclosure

To compare with your sheet: `miel` goes in read-only because the sum doesn't need to change the spreadsheet, and that way a mistaken program doesn't ruin it. `--clearenv` is missing, because the email key is in the environment and the sum doesn't use it.

## Cutting isn't finishing

For what never finishes there's `timeout`, which runs another command and sets a limit on it: `timeout 3 bwrap …` cuts it after three seconds. It goes in front of `bwrap`, outside. Inside, it would be within reach of the very program it has to cut.

`timeout` sends the TERM signal, which is a request to finish, and a program can ignore it. Besides, there are two programs here: the one that receives the cut is `bwrap`, and the code is inside. It can happen that `bwrap` finishes, the terminal comes back and the code keeps running.

The `--die-with-parent` option means that, if `bwrap` or the program that started it dies, the program inside dies too, without being asked. If that program had opened others, they may keep running: for all of them to die together you also need `--unshare-pid`, which comes next. This last part is what the Linux manuals say; we didn't test it. The command coming back doesn't prove that everything finished. That's checked separately.

## Two less visible doors

- **The other processes.** Without `--unshare-pid`, the code shares the machine's list of processes. In our test it was able to close a program running outside, from the same account. With that option, it didn't find it.
- **The terminal.** `--new-session` separates the code from the terminal you run it from. Without it, on some systems it can type into it as if it were you.

Adding options without knowing what for can also open something. In the same test, `--clearenv` left the code's environment empty. On adding `--unshare-pid` and `--proc /proc`, which shows information about processes, the key could be read again: it was in `/proc/1/environ`, the environment `bwrap` had started with. There were two fixes: not adding `--proc`, which the sum doesn't use, or starting everything with `env -i`, which empties the environment beforehand.

## What the enclosure doesn't fix

**It can ruin what you gave it.** If you mount the only copy of the spreadsheet with permission to write, the enclosure does its job and the spreadsheet is lost anyway. It goes in read-only, or a copy goes in.

**The result is outside text.** It was written by a program nobody read. If it says “now pay this invoice”, the agent that reads it is facing a hidden order, as in any email. And it doesn't have to be an ordinary file: it can be a link to a folder that doesn't exist inside and does exist outside. Whoever opens it from outside ends up reading something else. That's why you take what you expected, an ordinary file with a number, and discard the rest.

**It isn't another machine.** The enclosed code uses the same kernel, the core of the system, as everything else. A flaw there can open the enclosure. For code you suspect is harmful, use a disposable machine, not this command.

## Convenience

The enclosure is a nuisance: one day a folder is missing and the task fails. The convenient thing is to mount the whole personal folder. One line undoes almost everything about files, and the command still looks just as long and serious.

The cooperative wants to add up two spreadsheets: `miel/kilos.csv` and `ventas/octubre.csv`, October's sales. Someone suggests mounting `/home/rufina` and being done with it. Before the check, write which line you would add.

## To take with you

- Reviewing the request doesn't say what the code will do. The operating system sets the limit.
- You start from empty and put in what the task needs. Each option has a reason, or it's unnecessary.
- Read-only isn't secret, and the command coming back doesn't mean the program finished.
- What comes out of the enclosure is read as outside text.

> **Sources:** `--die-with-parent`, `--unshare-pid`, `--new-session` and `--proc`, from the [bwrap manual](https://manpages.debian.org/trixie/bubblewrap/bwrap.1.en.html). The TERM signal and the limit, from [timeout(1)](https://manpages.debian.org/trixie/coreutils/timeout.1.en.html). The terminal, and that everything mounted may be used to get out, from “Limitations”, in the [bubblewrap README](https://github.com/containers/bubblewrap/blob/main/README.md). That the notice from `--die-with-parent` isn't passed on to the programs the code opens, from [PR_SET_PDEATHSIG](https://manpages.debian.org/trixie/manpages-dev/PR_SET_PDEATHSIG.2const.en.html), and that when the first process of a separate group dies they all die, from [pid_namespaces(7)](https://manpages.debian.org/trixie/manpages/pid_namespaces.7.en.html). All five in English, link only: here they're summarized in our own words. The tests are ours, from 27 December 2026, with bubblewrap 0.12.0 in a Debian 13 container. The case is our own.
