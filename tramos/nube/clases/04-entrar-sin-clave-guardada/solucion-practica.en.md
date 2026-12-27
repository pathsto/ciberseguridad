---
original: e59c6bef5fe4
---
# Solution: eight identities and ten tokens

Compare one part at a time. Where there is more than one good answer, it says so.

## Part 1

1. **AWS.** People get in through an identity provider that gives them temporary credentials. A program on an AWS machine receives temporary credentials from a role, and long-lived keys no longer have to be handed out. One outside can use them too, but they have to be delivered to it, for example with a token.
2. **Google.** A key may have been copied without anyone knowing. If it is changed often, it is more likely that it no longer works when someone finds it. If it expires on its own in production, the service may be cut off.
3. **Google.** GitHub uses the same issuer address for every organization: it identifies GitHub, and not yours.
4. **GitHub.** `sub` doesn't say the branch if the job uses an environment or if a pull request triggered it. With a Git tag it doesn't either: it says the tag. The new format prevents another account, with a recycled name, from producing the same `sub`. Repositories created after 15 July 2026 get it on their own, and so do those that change name or owner after that date.

## Part 2: the table

None of today's credentials expires. They are all valid until someone withdraws or changes them.

| Identity | Who else can use it if it is copied | What replaces it and how long it lasts | Deciding fact |
| --- | --- | --- | --- |
| **Celia** | **Delia already uses it.** So can whoever reads that email. It sees the dashboard and the spending, and can enter records | Their account at the Red's sign-in, with a second factor. The session lasts hours. The 2023 password is withdrawn | It is a person, and the sign-in already exists |
| **Nahuel** | Whoever copies the file or takes the laptop. **They can do everything** | The same: their sign-in account and a session of hours. The key is deleted | It is a person. It is the most urgent one, because of what it allows |
| **Delia** | Uses Celia's: the log doesn't tell them apart | Their own sign-in account, with permission to enter records and nothing else | It is another person, with another task |
| **Emergency** | Nine people, and whoever gets hold of the spreadsheet. It has no second factor | It is still a password that lasts. The rest changes: a new password, a second factor, stored offline and in more than one place, an alert every time it is used, and a change after using it | It has to work when the normal sign-in fails |
| **«catalogo-web»** | Whoever reads the configuration or a copy of the machine. **The agent already uses it** | Its machine's role. Temporary, and it renews on its own | It runs in the cloud |
| **«copias»** | Whoever reads the device's configuration. They can download the backups, with the data of the whole Red | **Nothing, today.** It keeps an access key | It only accepts that, and the manufacturer offers no other way |
| **«publicador»** | Whoever gets the key stored in the repository. They can change the catalogue | The GitHub Actions token, exchanged for a temporary credential. One hour is enough and it can be less | The cloud accepts those tokens |
| **«asistente-consultas»** | Whoever reads its configuration. They get in as if they were the site | Its own role, in a separate container. Temporary, and it renews on its own | It is another identity, with another task |

**The agent's row.** If you answered “the machine's role”, the key disappears, but the agent and the site receive **the same** credential. The agent can't be given less, and the log doesn't say which one it was. That is why it goes separately. Another virtual machine works too. So does the other way round: the site can be the one that moves.

**The duration.** The case doesn't give the numbers. Any period of minutes or hours is fine if you say how it is chosen. In AWS, a session with a token lasts one hour unless you ask for something else.

**If you added a second factor to Celia's password and nothing else**, it improves, and the credential still doesn't expire.

## Part 3: the key of «copias»

1. **Where.** In the program's configuration, on that device, in a file only the account it runs with can read. Not in the spreadsheet, an email or a repository. The cloud's secret manager doesn't solve it: to ask it for the key, the device would have to show another credential, which would have to be stored right there. Besides, the program only accepts its key.
2. **Who reads it.** The program. Nahuel administers the device and could see it, but doesn't need to: Nahuel creates a new one, places it and withdraws the previous one. The key's permissions are those of the task of «copias».
3. **How often.** For example, every 90 days, which is what Google recommends as a minimum, and whenever someone who administers leaves. AWS doesn't give a period. Another period is also valid if it has a reason, a date and someone responsible. **No automatic expiry:** if nobody changes it in time, one night there is no backup. Google does suggest it for a third-party tool that only accepts keys, when the access is temporary. «copias» runs every night. Better a reminder two weeks before, and another if a backup doesn't show up. If you chose to give it an expiry, there has to be something that warns beforehand, and you have to say what happens if nobody responds.
4. **The order, with no hurry:**

| Step | What to look at before going on |
| --- | --- |
| Create the new key | The old one is still active |
| Place it in the program, in the daytime | The program read it |
| Run a backup by hand and **download an old one** to a test location | Both work with the new one |
| Let the 11 pm backup go by | That night's backup is there |
| See when the old one was last used | Nobody used it after the change. If someone did, find out who before going on |
| Deactivate the old one | The next night's backup is there |
| Delete it, a week later | Nobody asked for it |

   Your order can merge steps. What doesn't change: first create, then check, only then withdraw, and deactivate before deleting.

5. **If it was already copied, on Tuesday at 10:**
   - **Deactivate the old one now**, from the cloud. You don't need to reach the device. The next backup is at 11 pm: there are thirteen hours to place the new one, and almost certainly none is lost.
   - Create the new one, go to the device, place it and run a backup by hand.
   - Look at the log **since 6 pm yesterday**: what was done with the old key and what wasn't the program. A backup ran last night, and that one is expected.
   - Check that the stored backups are there and that one can be restored: the key also allows saving.
   - Cut off the temporary credentials someone may have requested with it, by changing the permissions, or write down until when they may be valid.
   - Delete the old one when it is no longer needed to investigate.

   Deactivating **moved**: it went to the beginning. The wait with both active **disappeared**. Looking at the log, reviewing the backups and cutting off what is temporary **were added**. Creating the new one first and deactivating the old one right away is also valid, if it is a matter of minutes. Waiting to reach the device adds an hour with the key open, and gains nothing: at that time no backup is running.
6. **Deactivating the key doesn't fix** what was already downloaded, what was changed or the temporary credentials that are still valid. **Deleting the email doesn't fix** anything about the key: forty people may already have read or saved it.

## Part 4: the ten tokens

“Yes” in the last three columns means it gets in.

| Token | Right job? | Value that shows it | comodin | nombre | identificadores |
| --- | --- | --- | --- | --- | --- |
| **T01** | **Yes** | Both identifiers are the ones in F2 | yes | yes | yes |
| **T02** | No | `ref`: it is a pull request | **yes** | no | no |
| **T03** | No | `repository_owner_id`: it is another organization, `red-calafate-sur` | **yes** | no | no |
| **T04** | No | `repository_id`: it is `talleres` | **yes** | no | no |
| **T05** | No | `ref`: it is the branch `main-pruebas` | **yes** | no | no |
| **T06** | No | `environment` and `workflow`: it is the job `probar` | **yes** | no | **yes** |
| **T07** | **Yes** | Both identifiers. The name changed (F3) | no | no | yes |
| **T08** | No | Both identifiers: another account took the previous name | **yes** | **yes** | no |
| **T09** | **Yes** | Both identifiers, which are now also in `sub` (F4) | no | no | yes |
| **T10** | No | `ref`: it is a pull request | no | no | no |

Other values that are also valid: `sub` in T02 to T06 and in T10; `workflow` in T02 and T10; `repository` in T03 and T04. In **T08**, `sub` and `repository` do **not** work: they are the same, letter by letter, as those of T01.

## Part 5

7 get in with **comodin**, 2 with **nombre** and 4 with **identificadores**. This is the real output of the third one, run with Python 3.14.4 on Linux:

```text
$ python3 entrar.py condicion-identificadores.json
T01  entra
T02  no entra  por ref (refs/pull/18/merge)
T03  no entra  por repository_owner_id (55018462), repository_id (902776314)
T04  no entra  por repository_id (880149961)
T05  no entra  por ref (refs/heads/main-pruebas)
T06  entra
T07  entra
T08  no entra  por repository_owner_id (60733915), repository_id (931520488)
T09  entra
T10  no entra  por ref (refs/pull/31/merge)
Entran 4 de 10.
```

- **comodin** lets in six that aren't the right job: T02, T03, T04, T05, T06 and T08. T02 is the pull request, a change nobody accepted. T03 is the other organization: `red-calafate-sur` starts the same.
- **nombre** keeps out T07 and T09, which are the Red's with the new name. The condition was left written with the previous one.
- **T08** gets in with **nombre** and not with **identificadores**. The name became free in March and another account took it. The condition still trusts letters that now belong to someone else.
- **identificadores** lets in T06, the job `probar`. It looks at which repository and which branch it comes from, and both are right. It doesn't look at **which job** it is.

## Part 6: your condition

One that works, with a single value:

```json
{
  "StringEquals": {
    "sub": "repo:bibliotecas-calafate@41207733/catalogo@880145207:ref:refs/heads/main"
  }
}
```

Another, with four:

```json
{
  "StringEquals": {
    "repository_owner_id": "41207733",
    "repository_id": "880145207",
    "ref": "refs/heads/main",
    "workflow": "publicar"
  }
}
```

Of the ten, the first lets in only T09. The second, T01, T07 and T09. The first keeps `probar` out because, with an environment, `sub` ends in `environment:pruebas`. There are other right ones. This is the real output of the checker, with the first one and the table above:

```text
$ sh check.sh .
La tabla de los diez tokens
bien   los diez tokens están decididos, con un dato que lo muestra
bien   previste lo mismo que dan las tres condiciones
Tu condición
bien   entra el trabajo que publica hoy
bien   quedan afuera los 16 que no corresponden
Todo bien.
```

It says: the ten tokens are decided, with a value that shows it; you predicted what the three conditions give; the job that publishes today gets in; the 16 that aren't the right job are kept out; all fine.

- **If the Red changes its name again**, the first stops accepting its own job: it fails closed. It is a nuisance, and it opens to nobody. The second keeps working, because it doesn't look at names.
- **What they don't control.** For example: what the job does once inside, which depends on the role's permissions; who can accept changes in `main`; or whether what it publishes is right. The first doesn't tell apart another job that runs on `main` without an environment either.

## Part 7: the theatre

| Token | Right job? | Gets in with the proposal? | Deciding value |
| --- | --- | --- | --- |
| **a** | Yes | Yes | Repository `811460392` and environment `produccion` (G1 and G2) |
| **b** | No | **Yes** | The repository is `talleres` (G6). The `*` after the `@` skips over it |
| **c** | No | **Yes** | The environment is `produccion-ensayo`. The `*` at the end lets it through |
| **d** | No | No | It doesn't use any environment, and `enviar` does. It doesn't end in `environment:…` |

**The proposal** has the shape of the new format and doesn't look at any identifier: they are covered by a wildcard. Corrected:

```json
{ "StringEquals": { "sub": "repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion" } }
```

The branch isn't there, and here it is covered in another way: the environment only accepts `main` (G1). If someone changes that setting, the condition doesn't find out.

**With the identifier `700312845`**, the newsletter would have stopped going out when the repository was created again: it is a different one, even if it has the same name. It failed closed, which is what you want. You check that the new one is the theatre's and change the number. You don't fix it with a wildcard.

**The identities.** «entradas»: its machine's role, temporary and renewed on its own. Mora: their own account, with a second factor, permission to download the expenses and a session of hours. Getting in twice a year doesn't justify sharing the password, which also has to be changed. The lighting desk: an access key, with permission only for its programs, a period for changing it and someone responsible.

**The lighting desk's key**, two hours before the show. There are two good ways out, depending on what is known:

- If placing a new one takes minutes: create, place, test and deactivate the old one, all before the show.
- If the desk already has today's programs loaded: deactivate now and place the new one afterwards.

Leaving it active until tomorrow is accepting that someone else can read or overwrite the desk's programs. It can be a decision, if it is written down and someone takes it. It isn't “nothing will happen”. In all three cases, you look at the log afterwards.
