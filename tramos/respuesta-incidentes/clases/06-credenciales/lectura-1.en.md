---
original: 1d1f89c12193
---
# How far it reaches (8 min)

Someone got into a machine. There were saved keys, open sessions and passwords in the browser. All of these are **credentials**: what a system accepts as proof that you are you, or that a program has permission.

Today's question isn't which ones were used. It is **which ones the intruder could read**.

## Exposed doesn't mean used

A credential is **exposed** if the intruder could read it. Copying a key takes a second and often isn't recorded. If no log shows a strange use, that says nothing was seen, not that nobody has it.

The guide from PagerDuty, a company that handles outage alerts, puts it bluntly: the passwords and keys stored on the affected machine are considered compromised, however they were stored.

## One leads to another

With each exposed credential you ask two questions:

1. **What does it open?**
2. **Which other credentials can be read from there?**

The ones that turn up in the second question are exposed too, and you ask again with them. You finish when no new one turns up. That is its **reach**.

## A worked case

**Fictional case.** At a music school, someone got into the computer `recepcion`. Yanina has this table:

| Credential | What it opens | Where it can be read from |
| --- | --- | --- |
| `ssh-taller` | The server `aulas`, with the account `taller` | `recepcion` |
| `contrasena-caja` | The fees program | `recepcion` |
| `token-avisos` | Sending messages to the families | `aulas`, with the account `taller` |
| `clave-alumnos` | The student database | `aulas`, only with the account `root` |
| `contrasena-yanina` | The fees program | Yanina's notebook |

A **token** is a long key that a program uses to identify itself, without anyone typing it. `root` is the account that can do everything on a Linux machine.

Yanina draws the route:

```text
recepcion ──┬── ssh-taller ── aulas, as taller ── token-avisos ── messages
            └── contrasena-caja ── fees program
```

And reads it line by line:

- **There were two on `recepcion`.** Exposed.
- **`ssh-taller` opens `aulas`,** and there the account `taller` can read `token-avisos`. Exposed as well, even though it was never on `recepcion`.
- **`clave-alumnos` is on the same server, and can't be reached.** Only `root` reads it, and the account `taller` can't become `root`. What counts is which account you go in with, not the name of the machine.
- **`contrasena-yanina` is on paper.** It can't be reached.

Three are exposed. The other two are left alone, and Yanina notes why. If it later turns out that `taller` could use `sudo`, which gives `root` permissions, the working-out is done again.

## Deleting it doesn't revoke it

Someone suggests deleting `ssh-taller` from `recepcion`. It isn't enough: whoever copied it still has it, and `aulas` still accepts it. **What decides whether a key works is the door, not the file it was in.**

With Git, moreover, it isn't even deleted. Git keeps every version of a project. In this example, an invented key was removed from the file in the second change:

```sh
git log --oneline -S 'CLAVE-DE-EJEMPLO-4471'
git show HEAD~1:avisos.conf
```

`git log` lists the changes; `--oneline` shows one per line, and `-S` leaves only the ones that added or removed that text. `git show` shows a file as it was: `HEAD~1` is the change before the last one. The output, from a project in Spanish, where the messages say “Remove the key from the file” and “Add the notices”:

```text
2a3ef2c Sacar la clave del archivo
ea71e1e Agregar los avisos
destino = avisos.example
clave = CLAVE-DE-EJEMPLO-4471
```

Today's file no longer has it, and the key is still there. What disables it is **revoking** it: making the door stop accepting it.

Before the check, cover the drawing and say why `token-avisos` is exposed and `clave-alumnos` isn't.

> **Source:** that what is stored on the machine is considered compromised, from “Assess Risk” in [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). That removing a secret from the code isn't enough and it has to be revoked, from [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), by GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: paraphrase. The school is our own. The Git output comes from a test repository, with Git 2.53.0; the number of each change will be different in yours.
