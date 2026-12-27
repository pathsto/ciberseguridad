---
original: e13a3f1b7834
---
# Eight identities and ten tokens (180 min)

The practice adds up to 180 minutes in seven parts. You can stop at the end of any of them: the “To resume” note says what to keep. **If you do it over two days, stop at the end of part 3.**

**Help allowed: documentation** in parts 1 to 3, 5 and 6: the class texts, the lab's README and the linked pages. It is for looking up how something is used, not for being given the result. In parts 4 and 7, **no help**: only your notes and these instructions. It is free, and no account is needed on any platform. The internet is used for part 1 and to download the lab.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. **If a step fails**, write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The tokens are invented, carry no signature and can't be used to get in anywhere. No program connects to anyone. Don't look for those organizations on the internet.

## 1. Four pages, in parts (25 min)

Copy the short sentence you rely on.

1. **AWS, [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html).** The first two sections: “Require human users to use federation…” and “Require workloads to use temporary credentials…”.
   - What does it ask people to get in with?
   - What does a program that runs on an AWS machine receive? What no longer has to be handed out?
   - Can a program that runs outside use temporary credentials?
2. **Google, [Best practices for managing service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys).** “Rotate service account keys to reduce security risk caused by leaked keys” and the next one, “Use expiry times to let keys expire automatically”. A service account is a program's identity.
   - Why does it help to change a key that nobody has copied, as far as anyone knows?
   - What can happen in a production service if the key expires on its own?
3. **Google, [Best practices for using Workload Identity Federation](https://docs.cloud.google.com/iam/docs/best-practices-for-using-workload-identity-federation).** “Use attribute conditions when federating with GitHub…”. A tenant is each organization that uses the same platform.
   - Why isn't it enough to look at who issued the token?
4. **GitHub, [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc).** “Example subject claims” and “Immutable subject claims”. A claim is a value in the token.
   - When does `sub` not say the branch? Find two cases.
   - What problem does the new format solve? Which repositories get it on their own?

**If a page doesn't open**, go on with the others and with the readings, which explain the same. Write down which one was missing.

**To resume:** your answers.

## 2. Eight identities (35 min)

The **Red de Bibliotecas Populares Calafate**, a network of community libraries (“the Red” from here on), has its catalogue, its backups and an agent in the cloud. Celia Brizuela coordinates, Nahuel Ortiz looks after the systems and Delia Quiroga enters the catalogue records. This is what Nahuel wrote down in mid-December 2026:

| Identity | What it gets in for | How it gets in today |
| --- | --- | --- |
| **Celia** | Looks at the dashboard and the spending | Cloud username and password, since 2023 |
| **Nahuel** | Administers everything | Access key in a file on their laptop, since March 2024 |
| **Delia** | Enters records | With Celia's username; Celia sent the password by email |
| **Emergency account** | Recovering access if nobody else can get in | Password, with no second factor, in a spreadsheet shared with nine people |
| **«catalogo-web»** (catalogue website) | Reads the catalogue and shows it | Runs on a virtual machine in the cloud. Access key in its configuration file |
| **«copias»** (backups) | Saves and downloads the backups | Runs on a device in the central library. It is a closed program: it only accepts an access key, and the manufacturer offers no other way. The key is in its configuration |
| **«publicador»** (publisher) | Saves the new catalogue when a change is accepted | Runs on GitHub Actions. Access key stored in the repository's settings |
| **«asistente-consultas»** (enquiries assistant) | The agent reads what is published in order to answer | Runs on the same machine as «catalogo-web», with a copy of its key |

None of those keys and passwords expires. Nahuel also found this out:

- The Red already has a sign-in place for its email, with one account per person and a second factor. The cloud accepts it.
- The provider gives a role to each virtual machine, and can give another to each container that runs separately.
- The cloud accepts GitHub Actions tokens.

Make a table with one row per identity and these columns:

1. **How long** today's credential lasts.
2. **Who else can use it if it is copied.** Say where it can be copied from and what whoever has it could do. Also look at whether someone else **already** uses it.
3. **What replaces it.** What it will get in with and how long that will last.
4. **Which fact in the case** made you choose that replacement.

For one of the rows with an access key there is no replacement today: say which one and which fact shows it. The emergency account is a different case: its password lasts on purpose. Write what you would change in it anyway.

**Before going on**, review the agent's row: with your replacement, does it receive the same credential as the site?

**To resume:** the table.

## 3. The key that stays (25 min)

For the row that has no replacement, write half a page:

1. **Where it is kept** and where not. Would the cloud's secret manager help?
2. **Who reads it**, and what Nahuel can do without reading it.
3. **How often it is changed.** Choose a period, say why and who gives the reminder. Do you give it an expiry?
4. **In which order**, so as not to stop the work. «copias» runs every night at 11 pm. Each step, with what you look at before going on to the next. Don't forget what it rarely does: downloading a backup to restore it.

Now one fact changes:

> **Tuesday, 10 in the morning.** The key is visible in a screenshot that was sent yesterday at 6 pm to a mailing list of forty people. Nahuel can reach the device in an hour.

5. Write the order again. Mark which step moved, which one disappeared and what was added.
6. What does deactivating the key **not** fix? And deleting the email?

The solution to compare these two parts with is at the end of the practice. It opens when you save your result: if you stop here, don't open it yet, because it also has the parts that follow.

**To resume:** the table and the half page. **It is the best place to stop.**

## 4. Ten tokens on paper (35 min)

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/nube/labs/04-entrar-sin-clave-guardada/inicial` to a place of your own and call it `tokens`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `tokens`. If the path has spaces, it goes in quotes.

| File | What it is |
| --- | --- |
| `tokens.json` | The values of ten tokens that asked to get in during 2026 |
| `condicion-comodin.json`, `condicion-nombre.json` and `condicion-identificadores.json` | The three conditions: wildcard, name and identifiers. Don't touch them |
| `condicion-mia.json` | Yours, empty. It is for part 6 |
| `tabla.csv` | Your table: ten rows to complete |
| `entrar.py` and `condiciones.py` | The programs. Don't touch them |

The ten passed the first checks: signature, issuer, audience and expiry were right. This is the sheet of the job that has to receive the role «publicador»:

> - **F1.** It is the job `publicar` (publish) of the repository `catalogo`. It runs when a change is accepted in the `main` branch, and it doesn't use any environment. It is the only one that has to get in.
> - **F2.** The Red's organization on GitHub has the identifier `41207733`, and the repository `catalogo`, `880145207`.
> - **F3.** The organization was called `red-calafate`. On 2 March 2026 it changed its name to `bibliotecas-calafate`. It is the same one, with the same repositories. The previous name became free.
> - **F4.** On 1 October, the Red turned on the new format of `sub`, with identifiers.
> - **F5.** In `catalogo` there is another job, `probar` (test). It checks the links on each pull request, with no environment, and also after each change in `main`, there with the environment `pruebas` (tests). It doesn't publish anything.
> - **F6.** The Red has another repository, `talleres` (workshops). It doesn't publish to the catalogue.

And these are the conditions someone proposed for the role. The first two were written in January:

| Condition | Asks for |
| --- | --- |
| **comodin** (wildcard) | `StringLike`: `sub` like `repo:red-calafate*` |
| **nombre** (name) | `StringEquals`: `sub` equal to `repo:red-calafate/catalogo:ref:refs/heads/main` |
| **identificadores** (identifiers) | `StringEquals`: `repository_owner_id` equal to `41207733`, `repository_id` equal to `880145207` and `ref` equal to `refs/heads/main` |

4. Open `tokens.json` with a text editor and complete `tabla.csv`, with an editor or a spreadsheet. **Don't run anything yet.**
   - `corresponde` (is it the right one): `yes` or `no`. Is that token from the job on the sheet? You decide it with the sheet, not with the conditions.
   - `dato` (value): the name of the value that shows it, as it is in the file. If it isn't the right job, one that contradicts the sheet. If it is, one that confirms that the repository is the Red's and that another account can't repeat. You can put more than one: `ref and workflow`.
   - `comodin`, `nombre` and `identificadores`: `yes` or `no`. Would it get in with that condition?
   - `explicacion` (explanation): it stays empty for now.

   A row from another case, complete: `T99,no,ref,yes,no,no,`. If a text has commas, it goes in double quotes.
5. Before going on, write how many get in with each condition, and how many of those aren't the right job.

**To resume:** the `tokens` folder, with the table complete.

## 5. What you predicted and what you got (20 min)

1. Run each condition. `entrar.py` (get in) compares it with the ten tokens:

   ```sh
   python3 entrar.py condicion-comodin.json
   python3 entrar.py condicion-nombre.json
   python3 entrar.py condicion-identificadores.json
   ```

   On Windows, write `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down. Each line says `entra` (gets in) or `no entra` (doesn't), and which value kept it out.
2. Where you predicted something else, **don't change it**: write in `explicacion` what you missed.
3. Run the checker from your `tokens` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/nube/labs/04-entrar-sin-clave-guardada/check.sh . tabla
   ```

   The dot is the folder you are in. Without `sh`, for example on Windows: `py PATH\tramos\nube\labs\04-entrar-sin-clave-guardada\comprobar.py . tabla`. If a row fails, go back to the sheet before changing it. The checker doesn't read your explanations: it only looks at whether they are there.
4. Answer, with the numbers of the tokens:
   - Which ones does **comodin** let in that aren't the right job? Look for the pull request and the other organization.
   - Which right ones are kept out with **nombre**? Why?
   - Which token gets in with **nombre** and not with **identificadores**? What happened to the Red's previous name?
   - Does **identificadores** let in any that isn't the right job? What is it failing to look at?

**To resume:** the table, the output and the four answers.

## 6. Your condition (20 min)

Write in `condicion-mia.json` the condition for the role «publicador», from today on. Today is mid-December 2026: the new name and the new format of `sub` apply. It has to:

- let in the job `publicar` as it arrives today;
- keep out the seven that weren't the right job, and other similar ones the checker brings.

The old tokens that were the right job may get in or not: they have already expired. There is more than one right condition. You can use `StringEquals`, `StringLike` and `StringNotEquals`, with one or several values: **all of them have to be met**. This is the format, with two values from another case:

```json
{
  "StringEquals": {
    "repository": "coro-ejemplo/sitio",
    "workflow": "ensayo"
  }
}
```

1. Before testing it, write which of the ten tokens will get in.
2. Run `python3 entrar.py condicion-mia.json` and then the whole checker:

   ```sh
   sh PATH/tramos/nube/labs/04-entrar-sin-clave-guardada/check.sh .
   ```

   It has to end in «Todo bien.» (all fine). It tests a fixed list of tokens: it doesn't test every possible one. If you can't get it in fifteen minutes, open `solucion/condicion-mia.json` in the lab, copy it and explain in your own words what keeps out each of the seven.
3. What happens to your condition if the Red changes its name again? Does it fail open, letting in someone who isn't the right one, or fail closed, keeping out the one who is?
4. Write one thing your condition does **not** control, even if the token is the right one.

In a real AWS account, these values are written with the issuer in front, `token.actions.githubusercontent.com:sub`, and the condition also asks for the audience, `aud`. AWS also doesn't accept a condition for GitHub that doesn't look at `sub`: the other values are added to that one. Don't copy the class's one into a real account: follow the provider's guide.

**To resume:** the condition, the output and your answers.

## 7. The theatre (20 min)

On paper and **without help**. Fictional case.

A community theatre has its tickets and a newsletter in the cloud. Its organization on GitHub is called `teatro-ejemplo`, with the identifier `52210977`. Its repositories use the new format of `sub`.

> - **G1.** The job `enviar` (send), in the repository `boletin` (newsletter), has to receive the role «boletin». It uses the environment `produccion` (production). On GitHub, that environment is set up to accept only the `main` branch.
> - **G2.** The repository `boletin` was deleted by mistake in November. It was created again with the same name. The earlier one had the identifier `700312845`; the current one, `811460392`.
> - **G3.** «entradas» (tickets) runs on a virtual machine in the cloud, with an access key from 2024. It is the only thing that runs there.
> - **G4.** Mora, the accountant, works outside the theatre and gets in twice a year to download the expenses. Mora uses the director's password.
> - **G5.** The lighting desk saves its programs in the cloud. It only accepts an access key.
> - **G6.** There is another repository, `talleres` (workshops). It publishes the workshops page, and it also uses an environment called `produccion`.

Someone proposes this condition for the role «boletin»: “It's the format with identifiers, so it's safe”.

```json
{ "StringLike": { "sub": "repo:teatro-ejemplo@*:environment:produccion*" } }
```

Four tokens arrive, with signature, issuer, audience and expiry right:

| Token | `sub` |
| --- | --- |
| **a** | `repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion` |
| **b** | `repo:teatro-ejemplo@52210977/talleres@700349102:environment:produccion` |
| **c** | `repo:teatro-ejemplo@52210977/boletin@811460392:environment:produccion-ensayo` |
| **d** | `repo:teatro-ejemplo@52210977/boletin@811460392:ref:refs/heads/main` |

Hand in, in no more than one page:

- for each token, whether it is the right job, whether it gets in with the proposal and the value that decides it;
- what is wrong with the proposal and your corrected condition;
- what would have happened to the newsletter if, before November, the condition had already asked for the identifier `700312845`, and what you would do;
- what «entradas», Mora and the lighting desk have to get in with, and how long each credential lasts;
- the lighting desk's key was copied, and the show starts in two hours: what you do now and which risk you accept.

**To resume:** save your answer before opening the solution.

> **Sources:** the pages in part 1 are by Amazon Web Services, link only, and by Google Cloud and GitHub, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The format of the values and the conditions is the one on those pages, explained in our own words. The lab, the tokens and the cases are our own and invented.
