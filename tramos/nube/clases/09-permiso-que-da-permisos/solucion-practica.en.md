---
original: c6c9546a7c0d
---
# Solution: drawing, walking and cutting

Your words and your program may be different. What you compare is each arrow with its line, where each path ends and what still works after the cut. The outputs are from this lab, with the program below.

## 1. The two pages

1. **Google.** It names three ways. *Authenticating as the service account*, acting as the account or creating a key for it: it is like **take** and **key**. *Using resources that have an attached service account*, using something that already has an account attached: it is like **machine**, although it is mostly about machines that already exist. *Allow policy, group, or custom role modifications*, changing a policy, a group or a role: it is like **open** and **write**. Letting someone use an account with more permissions is fine if it was decided on purpose, to go up for a while: it compares it with `sudo`. Before giving those permissions it asks you to consider which resources can be reached by acting as that account, whether that access is justified and whether there are protections on when it can be used.
2. **AWS.** The service could do for Alice what Alice can't: “the service could perform Amazon S3 actions on behalf of Alice”. It is limited with the line's resource, which says which role, and with the condition `iam:PassedToService`, which says to which service.

## 2. The drawing

| From | Step | To | Lines |
| --- | --- | --- | --- |
| `role/publicar-sitio` | machine | `role/catalogo-web` | `CrearMaquina` and `PonerRol` |
| `role/publicar-sitio` | machine | `role/copias` | `CrearMaquina` and `PonerRol` |
| `user/marga` | key | `user/celia` | `RenovarClaves` |
| `user/marga` | key | `user/nahuel` | `RenovarClaves` |
| `user/marga` | key | `user/teo` | `RenovarClaves` |
| `user/marga` | key | `user/carteleria` | `RenovarClaves` |
| `user/teo` | take | `role/mantenimiento` | `TeoLoToma` |
| `role/mantenimiento` | write | any permission | `AjustarPermisos` |

There are eight, plus Nahuel's to “any permission”.

**The ones that look like arrows and aren't:**

- **Celia to the roles.** Celia has `iam:PassRole` on `*` and can't create machines. It is half an arrow. No task asks for it: it is worth removing, even if today it leads nowhere.
- **`publicar-sitio` to `asistente-consultas`.** It can pass that role, and its trust policy names the container service, not EC2.
- **`mantenimiento` to the other roles.** It can write their permissions, and that doesn't make it act as them. The one that counts is the one pointing at itself: `role/*` includes it.

## 3. The walk

Gap 1:

```python
    crea = permitido(nube, quien, "ec2:RunInstances", MAQUINA)
    pasa = permitido(nube, quien, "iam:PassRole", arn(rol), {"iam:PassedToService": EC2})
    return crea and pasa and confia_en(nube, rol, EC2)
```

Gap 2:

```python
            if hacia not in caminos:
                caminos[hacia] = caminos[actual] + [(actual, paso, hacia)]
                pendientes.append(hacia)
```

Gap 3:

```python
    for identidad in caminos:
        if permitido(nube, identidad, accion, recurso):
            return caminos[identidad]
```

```text
Your program (gaps 1 to 3)
fine   the 19 cases give what they have to give
```

**The most common mistakes.** In 2, not asking whether the identity is already there: the program warns that the walk doesn't end. Also, storing only the last step and losing the earlier ones. In 3, putting a `return None` inside or after the `for`: it stops before looking at the **write** step, and Teo's path disappears.

**Without the trust**, two extra arrows appear from `publicar-sitio`: to `asistente-consultas` and to `mantenimiento`. Neither role trusts EC2, so that machine wouldn't receive them.

## 4. Three paths

```text
Who reaches red-calafate-planillas/prestamos/2027-04.csv
  user/celia                directly
  user/nahuel               directly
  user/marga                user/marga --key--> user/celia
  user/teo                  user/teo --take--> role/mantenimiento, role/mantenimiento --write--> any permission
  user/carteleria           no
  role/publicar-sitio       role/publicar-sitio --machine--> role/copias
  role/catalogo-web         no
  role/copias               directly
  role/asistente-consultas  no
```

- **Marga** can create a key for any user. With one of Celia's, Marga reads the loans as Celia. With one of Nahuel's, Marga administers the account.
- **Teo** takes `mantenimiento`, which can change the permissions of any role, its own included. Teo can give it any permission, and one may be reading the loans.
- **The program that publishes the site** creates machines and chooses which role they get. If it gives them `copias` instead of `catalogo-web`, whatever runs there reads the spreadsheets.

The publishing program has no permission on the loans. What Nahuel found is true: three identities **read** them. Checking one by one answers who has the permission, not who can reach someone who has it. None of the lines in these three paths names the loans.

Marga reaches the other nine identities: the four users with a key and, through Nahuel, all the roles. A path that goes through the administrator reaches everything.

## 5. Cutting

**The attempt that looks good.** With the `Deny` in place, the row doesn't change:

```text
  role/publicar-sitio       role/publicar-sitio --machine--> role/copias
```

The `Deny` stops the requests of `publicar-sitio`. The machine asks for the loans, with `role/copias`.

**The three changes:**

| Line | Before | After |
| --- | --- | --- |
| `PonerRol`, of `publicar-sitio` | `*` | `role/catalogo-web`, and only towards `ec2.amazonaws.com` |
| `RenovarClaves`, Marga's | `user/*` | `user/carteleria` |
| `AjustarPermisos`, of `mantenimiento` | `role/*` | `role/catalogo-web` |

The first one ends up like this:

```json
{
  "Sid": "PonerRol",
  "Effect": "Allow",
  "Action": "iam:PassRole",
  "Resource": "arn:aws:iam::111122223333:role/catalogo-web",
  "Condition": {
    "StringEquals": { "iam:PassedToService": "ec2.amazonaws.com" }
  }
}
```

```text
The corrected cloud
fine   the 13 tasks still work
fine   nobody else reaches the loans with the five steps, not even if another identity that reads them is added tomorrow
       You changed: user/marga, role/publicar-sitio, role/mantenimiento
```

**The arrows afterwards:**

```text
user/nahuel --write--> any permission
user/marga --key--> user/carteleria
user/teo --take--> role/mantenimiento
role/publicar-sitio --machine--> role/catalogo-web
```

The last three are written tasks, and they end at the noticeboard, the catalogue and the site's permissions. The first is dealt with in part 6.

**Other ways that are also valid:**

- Giving Teo the `AjustarPermisos` line, already narrowed, and deleting `mantenimiento`. There is one identity fewer to look after; in exchange, Teo has that power all the time and not only when taking the role.
- A prefix such as `role/catalogo-*`. It works today, and it will include every role that starts that way: you have to take care over how they are named.
- Leaving `PonerRol` without the service condition. It cuts these paths, and lets `catalogo-web` be used in other services if its trust policy ever names them.

**The ones that aren't:** forbidding Marga the keys of Celia and Nahuel cuts today, and the path comes back when someone else who reads loans joins. Taking away the reading from `copias` cuts the path and leaves the Red without a backup.

**What Teo keeps.** Teo can write the permissions of `catalogo-web`, and could give the site the reading of the loans, by mistake or on purpose. Teo wouldn't read them with these five steps, but the site could, and it is public. The walk doesn't count it because it follows one identity at a time. Some ways of looking after it: an alert when those permissions change, someone else approving the change, or a cap on that role's permissions, which AWS calls a *permissions boundary*.

## 6. Whoever reaches everything

1. Someone has to create identities and change permissions. Whoever can change any permission can give themselves the ones they lack. Cutting it would take the job away.
2. A choice that can be supported:

   | What | What it reduces | What it doesn't solve | Who takes care of it |
   | --- | --- | --- | --- |
   | A separate account for administering | An everyday email or program handing over the whole account | What is done while using that account | Nahuel |
   | A second factor with a physical key | Someone getting in with only the password | An access key created for that account, if nothing asks it for the second factor | Nahuel, and Celia keeps the spare key |
   | Logs in a place Nahuel can't delete alone, and an alert to Celia when a permission changes | A change going through without anyone finding out | It doesn't prevent it: it tells you afterwards | Celia |

   The separate account and the second factor make it harder to use; the log with an alert lets you find out. Two people approving a change, high permissions only for a while or an emergency account kept safe are also valid, if you said what they don't solve.
3. **Marga**, by creating a key for Nahuel. And **Teo**, because whoever can give themselves any permission is an administrator. Nahuel's second factor protects Nahuel's sign-in. A new key is another way in, and it doesn't ask for it unless a policy demands it. That is why you cut the path first, and look after the account afterwards.
4. For example: “Three identities could reach the loans without anyone having decided it: Marga, Teo and the program that publishes the site. We narrowed one line in each path and the tasks still work. You, Nahuel and the nightly backup still reach them. We looked at five ways of acting as another identity; we didn't look at who can get into the machines already running. The permissions say who could, not whether anyone did: for that you have to look at the log”.

## 7. The park

| Identity | Reaches | Path |
| --- | --- | --- |
| `user/pablo` | directly | It is the task |
| `user/olivia` | **by steps** | Creates a key for `user/molinete-1`, and writes whatever permissions they like for it |
| `user/ramon` | **by steps** | Creates a machine with `role/juegos`; with that role, opens the trust policy of `role/seguro` and takes it |
| `role/asistente-parque` | no | It can pass any role, and it can't create a machine |
| `role/archivo` | no | Its permission covers the reports, and the `Deny` wins |

Here the form misleads. The only loose `*` that looks worrying is the assistant's, and it doesn't get there. The lines of Olivia and Ramón are well narrowed, each with its name or its prefix, and they do.

**Olivia's case.** Both lines name only turnstiles, so narrowing the names further changes nothing: one turnstile is enough. The problem is **putting the two together**: Olivia can use an identity and decide which permissions it has. You cut it by separating them. For example, Olivia renews the keys and someone else adjusts the permissions. Or Olivia is allowed to attach only a policy already written and approved, the turnstiles' one, instead of writing any. AWS also has a cap on permissions, the *permissions boundary*, which limits what a policy can give. If you proposed removing one of the two tasks without saying who does it, that part is missing.

If you put Ramón down as “no”, you probably stopped at `role/juegos`: the line names a single role, and that role doesn't read reports. What was missing was looking at the arrows that start from it.
