---
original: a9de403d8839
---
# Twelve credentials (170 min)

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: everything stays in `trabajo/`. The best place is after part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the linked pages. It is for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free, needs no account and, except for part 1, no internet.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**Everything is fictional.** At Radio Comunitaria Totoral, Marta Quiroga runs the radio, Iván Sosa looks after the systems and Lucía Ferreyra deals with the public. `asistente-programacion` is an AI agent that announces schedule changes by email.

On 8 July 2027, Iván finds that someone got into `edicion`, the computer where the programmes are edited. They used the account `estudio`, which exists only on that machine. At 13:50 UTC Iván isolates it: `edicion` stays on and has no network. It will be reinstalled another day.

- The service `publicar-grilla` and the agent run on **another** machine, `servidor`. As far as anyone knows, nobody got in there.
- No log shows that anyone has used the radio's credentials. There is no damage under way in sight either.
- Iván works from `notebook-ivan`, which was checked and is fine. Iván is sitting next to `servidor`: its keyboard can be used even if the key doesn't work.
- Each person has a different password in each place.

These are the twelve. The names are in Spanish: `contrasena` is password, `sesion` is session, `clave` is key, `copias` is backups, `servicio` is service, `socios` is members and `pruebas` is tests.

| Credential | Type | Who uses it | What it opens | Where it can be read from | Note |
| --- | --- | --- | --- | --- | --- |
| `ssh-ivan` | SSH key | Iván | `servidor/ivan` | `edicion` `notebook-ivan` | The account ivan can't use sudo on servidor |
| `contrasena-lucia` | password | Lucía | `panel/lucia` | `edicion` | The browser saved it |
| `sesion-lucia` | open session | Lucía | `panel/lucia` | `edicion` | It is opened with contrasena-lucia and lasts until somebody closes it |
| `clave-copias` | backup key | the nightly backup | `copias` | `edicion` `archivo` | The backup runs on archivo. Only recordings are kept there |
| `token-servicio` | token | the service publicar-grilla | `pagina` | `servidor/ivan` `servidor/root` | The service runs on servidor |
| `token-agente` | token | the agent asistente-programacion | `correo` | `servidor/ivan` `servidor/root` | The agent runs on servidor. It can only send |
| `contrasena-ivan` | password | Iván | `panel/ivan` | `notebook-ivan` | In a password manager |
| `sesion-ivan` | open session | Iván | `panel/ivan` | `notebook-ivan` | |
| `contrasena-marta` | password | Marta | `panel/marta` | `sobre-cerrado` | A sheet of paper in Marta's desk |
| `ssh-marta` | SSH key | Marta | `servidor/marta` | `notebook-marta` | |
| `clave-socios` | database password | the members program | `socios` | `servidor/root` | The program runs on servidor |
| `token-pruebas` | token | Iván | `correo-de-prueba` | `notebook-ivan` | To test the agent |

`servidor/ivan` is the machine `servidor` with the account `ivan`. `panel` is the page where the schedule is entered. If “Where it can be read from” has two places, it can be read in either of them.

## 1. Two texts (25 min)

1. In [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), by GitHub, read the introduction and steps 1 to 5. Skip what is only about GitHub's screens.
2. In [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), by PagerDuty, read “Compromised Data” and “Assess Risk”.
3. Answer in your own words and copy the short sentence you rely on:
   - According to GitHub's introduction, which three things do **not** prevent a leaked secret from being used?
   - In step 3, what is done first if the risk is high? And if you are worried about the service going down?
   - In step 5, what is done after putting the new secret in place?
   - For PagerDuty, does it matter how a key was stored on the affected machine?
   - “Assess Risk” asks for every key of the accounts used in the attack to be changed. Which account was it at the radio, and what does that change?

If a page doesn't open, go on with the other one and note which was missing.

**To pick up later:** save the answers.

## 2. How far it goes (30 min)

1. On paper, draw the route from `edicion`, like the one in the first reading. For each credential: what it opens, and which others can be read from there. Go on until no new one turns up.
2. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/06-credenciales
   python3 simular.py preparar en
   ```

   `preparar en` creates `trabajo/`, with five files to complete, in English. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
3. Turn your drawing into `trabajo/alcance.csv` (reach), with a text editor. `exposed` takes `yes` or `no`. In `route`:
   - if it is exposed, how it is reached, with the names from the table;
   - if it isn't, why it can't be reached.

   If a text has a comma, it goes in double quotes.
4. **Predict** how many the checker is going to mark, and check:

   ```sh
   python3 revisar.py alcance
   ```

   Don't go on until it says all twelve are there: the plans start from here.

**To pick up later:** save `trabajo/` and your drawing.

## 3. Three plans that fail (35 min)

In `planes/` there are three plans already written; the ones in English end in `.en.txt`. All three change exposed credentials, and all three fail. In the first, `edicion` **is still connected**: it is the only time in the class.

A plan has one step per line, and each step takes five minutes:

| You write | What it does |
| --- | --- |
| `create ssh-ivan` | There is a new one. The old one goes on working. For keys and tokens |
| `deliver ssh-ivan` | Whoever uses it moves to the new one |
| `revoke ssh-ivan` | The old one stops working. If you haven't created another yet, nobody can use it |
| `change contrasena-lucia` | The old one stops working and Lucía already has the new one. For passwords |
| `close sesion-lucia` | Closes all of Lucía's sessions. Lucía can log in again |
| `wait` | Lets five minutes go by |

After each step the intruder acts: uses everything they have, reads what they find and tries again.

With each plan, one at a time:

1. Open `planes/falla-1.en.txt` with an editor and read all of it.
2. In `trabajo/fallas.txt`, complete `expect_1:` with what is going to be left open, or what is going to stop, and why.
3. Run it:

   ```sh
   python3 simular.py correr planes/falla-1.en.txt
   ```

   Each step has a code, such as `p01`, and its time. At the end there is the access test: what the intruder opens with what they took, and how everyone ended up.
4. Complete `what_failed_1:`, with the step where it shows, and `fix_1:`.

Repeat with `falla-2.en.txt` and `falla-3.en.txt`. When you finish:

```sh
python3 revisar.py fallas
```

Answer on paper: in which of the three was the intruder left with nothing? Then why does it fail?

**To pick up later:** save `trabajo/`. **You can stop here.**

## 4. Your plan (40 min)

1. Write your order on paper. Next to each credential, put what must have happened before.
2. Turn it into `trabajo/plan.txt`: `from:` takes the machine you make the changes from, and `expect:`, on a single line, what the test is going to show and how many minutes each one is going to be down. Below, one step per line. Forty fit.
3. Run it and compare:

   ```sh
   python3 simular.py correr
   ```

   Each run is also saved in `trabajo/corridas.txt`.
4. If you want to change something, change it and run it again. Note which line of the output convinced you.
5. **Predict** what the checker is going to say, and check:

   ```sh
   python3 revisar.py plan
   ```

   It asks for three things: none of the exposed ones opens anything for the intruder, the others stay the same, and the service, the agent, the nightly backup, Iván and Lucía work with the new ones. If the service or the agent stopped, it has to be decided and noted: you write that in part 5.

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing. Any order that meets that is valid.
6. Try a change: copy your plan to `trabajo/otro.txt`, move **a single** step so that something fails and write in `expect:` what. Run it:

   ```sh
   python3 simular.py correr trabajo/otro.txt
   ```

**To pick up later:** save `trabajo/`.

## 5. The log and the report (20 min)

1. In `trabajo/bitacora.csv`, with the nine columns from the third reading and the simulator's times, which are already in UTC, note:
   - a `decision` entry with the chosen order and its reason. `quien` (who) takes Marta, who authorises it: one of the keys is Iván's, and nobody decides alone about what is theirs;
   - for each exposed credential, an `accion` (action) entry that names it in `que` (what) and cites in `evidencia` the step in which the old one stopped working, such as `p03`. One entry can take several credentials and several steps: `p02 to p04`;
   - if the service or the agent stopped, a `decision` entry for each one, which names it, gives the reason and cites the step in which the cut began. The service's is authorised by Marta; the agent's, by Marta or Iván.
2. Complete `trabajo/informe.txt` (report): the minutes each one was down; why those credentials, and not only the ones that were on `edicion`; why deleting a key from the file where it leaked isn't enough, and what isn't known.
3. Check this, and then everything together:

   ```sh
   python3 revisar.py informe
   python3 revisar.py
   ```

   The program looks for names, steps and numbers. It doesn't read whether your reasons are good: you compare that with the solution.

**To pick up later:** save `trabajo/`.

## 6. The rowing club (20 min)

On paper and with **no help**. Fictional case.

At a rowing club, someone got into the computer `boleteria`. On 2 August 2027, at 10:20 UTC, it was isolated. An agent, `avisador`, runs on another machine, `sede`, and sends messages to the members.

| Credential | Type | Who uses it | What it opens | Where it can be read from |
| --- | --- | --- | --- | --- |
| `ssh-carga` | SSH key | Bruno | `sede`, with the account `carga` | `boleteria` |
| `contrasena-tesoreria` | Password | Nélida | The fees program | `boleteria` |
| `sesion-tesoreria` | Open session | Nélida | The fees program | `notebook-nelida` |
| `token-avisos` | Token | `avisador` | Sending messages | `sede`, with the account `carga` |
| `clave-web` | Password | The club's web page | The page's database | `sede`, only with the account `root` |

- The account `carga` can't use `sudo`. `notebook-nelida` was checked and is fine.
- Since 9:40, members have been getting messages asking them to pay the fee into an account that isn't the club's. About twelve go out every five minutes. At 10:25 **they are still going out**, and `avisador` has no record of any of them.
- At 10:40, `avisador` has to announce that this afternoon's outing is cancelled.
- Nélida runs the club, and left it in writing that Bruno can cut the agent off without asking.
- Bruno is next to `sede` and can use its keyboard. Each step takes five minutes.

It is 10:25.

1. Which credentials are exposed, and by what route?
2. What does Bruno do first? Is it different from what you did at the radio? Say why.
3. Write the complete order. How many minutes is `avisador` down? How is this afternoon's news announced?
4. `sesion-tesoreria` was never on `boleteria`. Does anything have to be done about Nélida's sessions?
5. Write the `decision` entry for the cut, with its nine columns.
6. Someone writes: “Don't worry, I've already deleted `ssh-carga` from the ticket office”. What do you answer?

**To pick up later:** save the six answers before opening the solution.
