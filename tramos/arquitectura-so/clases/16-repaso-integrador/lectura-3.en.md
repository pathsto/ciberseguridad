---
original: d68072131e22
---
# What you show and what you take out first

## What gets published

The stage’s project is your server: the scripts that set it up, the sheet with the order and a **verification report** that says what evidence there is for each result. It goes to a repository, a folder with a history that other people can read. You validate it yourself, with the prompt or the short checklist in [`validar-proyecto.en.md`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/arquitectura-so/evaluacion/validar-proyecto.en.md): nobody else has to approve it.

Whoever reads it wasn’t at your machine. Neither was your assistant, if you validate with it. They can only believe what they can check. That’s why each row of the report has four pieces of data:

| Result | Evidence | How it was obtained | What it doesn’t show |
| --- | --- | --- | --- |
| 2 can be run twice | The second run says `igual` (same) three times; the two pictures match | In a folder, Bash 5.2 | That nginx understands the file |
| The server delivers the list | — | **Still to be run** on Debian 13 | — |

(Sample rows.) The second row doesn’t lower the report’s value: it raises it. It says where what you know ends.

## What doesn’t get published

Setting up a server leaves data about you in places you don’t expect:

| What | Where it appears | What goes in its place |
| --- | --- | --- |
| Keys, passwords, tokens | Configuration files, notes, the terminal’s history | Nothing. A text such as `CLAVE_AQUI` (key goes here) |
| Network addresses | The output of `ip` and `ss`, configuration | `192.0.2.10`: that block is reserved for documentation |
| The computer’s name, your account, `/home/…` | The start of every line in the terminal, logs, scripts | `servidor`, `usuaria` |
| People’s names and email addresses | Test lists, `ls -l`, the signature on each version in git | Made-up names, `persona@example.org` |
| The five full pictures | `/etc`, packages with their version, accounts | Only the lines that prove something |
| Screenshots | The taskbar, other windows | The text of the output, copied and shortened |

`127.0.0.1` and `0.0.0.0` can stay: they aren’t the address of anyone in particular. When you shorten an output, say that it’s shortened. When you replace a piece of data, too: otherwise, the reader sees an output that doesn’t exist.

## Deleting isn’t taking out

A git repository keeps **all the versions**. If you uploaded a key on Monday and deleted it on Tuesday, today’s file is clean and Monday’s is still in view for anyone who looks at the history. It may also be in copies other people made.

That’s why the order, if a key did get published, is:

1. **Revoke it or change it.** From that moment, the one people can see opens nothing.
2. Then decide whether it’s worth cleaning the history.

For the project there’s a simpler way out: don’t publish the folder you worked in. **Create a new, empty one and copy only the files you chose**, one by one. It’s easier to go over a short list of what goes in than to remember everything that would have to come out.

Before publishing it, search for your data with a script like the one in the practice. With one limit: it finds the patterns you gave it. “I found nothing” isn’t “there’s nothing.” The last review is yours, reading each file.

## To decide without help

Fictional case. Ramiro is going to publish their server and has prepared three versions of the same evidence:

1. A full screenshot of the terminal, with the date and the user name, “so that people can see it’s real.”
2. The command and its output as text, with the address changed to `192.0.2.10`, a note that says what was changed and what was shortened, and “run on Debian 13.”
3. The sentence “Tested, works perfectly on my machine.”

Before the check, decide which one is any use to someone who wants to check it and what each of the other two is missing.

## To take with you

- A symptom can belong to several units. First, who says it and what they were trying to do; then, the test that separates two causes.
- You change one thing at a time, with a written prediction that can be wrong. Restarting explains nothing.
- An observation holds for the moment it was made.
- You publish a short list of chosen files, in a new folder. A published key gets revoked first.

> **Source:** that a published key gets revoked or changed before cleaning the history, and where it can remain, from [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), in GitHub’s documentation; `192.0.2.0/24`, reserved for documentation, from [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html), and `example.org`, from [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606.html). They’re linked to. What the project contains, from the stage’s plan. The tables and the case are our own.
