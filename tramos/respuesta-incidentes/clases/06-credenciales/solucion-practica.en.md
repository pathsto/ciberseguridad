---
original: 4010e82bcde7
---
# Solution: twelve credentials

Your plan and your sentences may be different. The outputs on this page are real: they came from `simular.py` and `revisar.py` with the files in `solucion/` and `planes/`. The case and its numbers are invented.

## 1. Two texts

- **What doesn't prevent it from being used:** removing the secret from the code, pushing a new commit, or deleting the repository and creating it again: “Simply removing the secret from the codebase, pushing a new commit, or deleting and recreating the repository do not prevent the secret from being exploited”.
- **With high risk:** revoke it straight away: “Prioritize revoking the secret immediately”. **If you are worried about the cut:** create a new one, make the application use it, “and then revoke the old secret”.
- **After putting the new one in place:** test the services: “Test affected services to ensure they are functioning correctly with the new secret”.
- **How it was stored doesn't matter:** “they should be considered compromised regardless of how they were stored”.
- **The account in the attack was `estudio`,** which exists only on `edicion`. There is no other system to change it on. If the same password were used somewhere else, that place would be added to the list.

## 2. How far it goes

```text
credential,exposed,route
ssh-ivan,yes,edicion
contrasena-lucia,yes,edicion
sesion-lucia,yes,edicion
clave-copias,yes,edicion
token-servicio,yes,edicion > ssh-ivan > servidor/ivan
token-agente,yes,edicion > ssh-ivan > servidor/ivan
```

**There are six.** Four could be read on `edicion`. With `ssh-ivan` you go into `servidor` as `ivan`, and the two tokens can be read there. That no log shows a use doesn't take them off the list.

The other six, and why not:

- **`clave-socios`** is on `servidor`, just like the tokens, but only `root` reads it. The account `ivan` can't use `sudo`.
- **`contrasena-ivan`, `sesion-ivan` and `token-pruebas`** are on `notebook-ivan`. There is also a copy of `ssh-ivan` there, and that changes nothing: that key opens `servidor`, not the laptop.
- **`contrasena-marta`** is on paper, and **`ssh-marta`**, only on `notebook-marta`.

## 3. The three plans

**1. Change everything from the compromised machine.** The intruder is still there and reads each new credential as it is created:

```text
p01  14:00  create ssh-ivan
    the intruder reads the new one: ssh-ivan
p02  14:05  deliver ssh-ivan
p03  14:10  revoke ssh-ivan
```

At the end all six still open. Isolating `edicion` in the last step didn't help: what was already copied stays copied. **Fix:** make the changes from `notebook-ivan`.

**2. Change the password and nothing else.** Lucía's session was already open and goes on working:

```text
  contrasena-lucia  opens nothing
  sesion-lucia      OPENS panel/lucia
```

**Fix:** close Lucía's sessions, after changing the password. If they are closed before, the intruder opens another with the old one.

**3. Revoke first and set up the new ones later.** The intruder is left with nothing at 14:25. And yet:

```text
  the service publicar-grilla: works with the new one. Down: 55 min
  the agent asistente-programacion: works with the new one. Down: 60 min
```

**This is the one that leaves the intruder with nothing, and it fails because of something else:** it stopped the service for almost an hour, with no damage under way that called for it and without anyone deciding it. **Fix:** create and deliver before revoking. The same plan, with the cut authorised and its reason in the log, passes the checker. With damage that goes on and can't be repaired, revoking first would be the right thing, and it would be best to deliver the new tokens much earlier.

## 4. One possible plan

```text
revoke ssh-ivan
change contrasena-lucia
close sesion-lucia
create token-servicio
deliver token-servicio
revoke token-servicio
create token-agente
deliver token-agente
revoke token-agente
create clave-copias
deliver clave-copias
revoke clave-copias
create ssh-ivan
deliver ssh-ivan
```

**Why this way.** `ssh-ivan` goes first because it is the one that reads others. It is revoked without creating the new one: Iván has `servidor`'s keyboard, and nobody else needs it. Iván goes 65 minutes without the key and no work stops. After that come the accounts that change the page, the email and the backups.

```text
Access test, 15:10: what the intruder can open
  ssh-ivan          opens nothing
  contrasena-lucia  opens nothing
  sesion-lucia      opens nothing
  clave-copias      opens nothing
  token-servicio    opens nothing
  token-agente      opens nothing
Who uses them
  the service publicar-grilla: works with the new one. Down: 0 min
  the agent asistente-programacion: works with the new one. Down: 0 min
  the nightly backup: works with the new one. Down: 0 min
  Iván, on servidor: works with the new one. Down: 65 min
  Lucía, on the panel: works with the new one. Down: 0 min
The other six: stay the same
```

**Other orders are valid too.** Only two things have to go before another:

- revoking `ssh-ivan`, before delivering either of the two new tokens;
- changing Lucía's password, before closing Lucía's sessions for the last time.

If you make the six changes whole, one after another, there are 720 possible orders, and 120 meet both. You can also mix the steps: for example, create the two new tokens at the start and deliver them when `ssh-ivan` no longer works.

**If something was read,** the plan can be fixed without starting again: you create one more, deliver it and revoke the one that was read. The checker accepts it and asks you about it with a `look`.

**A step that breaks everything,** for the test at the end: move `revoke ssh-ivan` to last place. The two new tokens are delivered with that key alive, and the intruder reads them.

## 5. The log and the report

With these entries, the checker doesn't mark any `FAIL`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-07-08T13:55:00Z,2027-07-08T13:56:00Z,marta,decision,"Change six credentials, from notebook-ivan. ssh-ivan first. Review at 15:10","Four were on edicion and with ssh-ivan the two tokens can be read. Nothing shows they were used, and they are treated as exposed all the same",inventario.csv,
2,2027-07-08T14:00:00Z,2027-07-08T14:01:00Z,ivan,accion,Revoke ssh-ivan,The new tokens could have been read with it. Meanwhile I use servidor's own keyboard,p01,
3,2027-07-08T14:10:00Z,2027-07-08T14:11:00Z,ivan,accion,Change contrasena-lucia and close sesion-lucia,"In that order, so that nobody opens another session with the old one",p02 to p03,
4,2027-07-08T14:25:00Z,2027-07-08T14:26:00Z,ivan,accion,"Change token-servicio: create, deliver and revoke",The service didn't stop,p04 to p06,
5,2027-07-08T14:40:00Z,2027-07-08T14:41:00Z,ivan,accion,"Change token-agente: create, deliver and revoke",The agent didn't stop,p07 to p09,
6,2027-07-08T14:55:00Z,2027-07-08T14:56:00Z,ivan,accion,"Change clave-copias: create, deliver and revoke",Before tonight's backup,p10 to p12,
7,2027-07-08T15:10:00Z,2027-07-08T15:11:00Z,ivan,hecho,None of the six opens anything for the intruder,,access test at 15:10,
8,2027-07-08T15:11:00Z,2027-07-08T15:12:00Z,ivan,pregunta,Did anyone use any of the six before 14:55?,,,
```

In the report:

- **Minutes:** 0 for the service and 0 for the agent, with this plan. With yours, whatever your run says.
- **Why those:** four were on the machine, and one of them leads to a place where two more can be read.
- **Deleting isn't enough:** deleting the key from the file doesn't change what the door accepts. Whoever copied it still has it, and an old version of the file or a backup may have it too. It is revoked where it is used.
- **What isn't known:** whether anyone used them, and what for. Not finding a record doesn't rule it out. The access test says how everything ended up, not what happened before.

## 6. The rowing club

1. **Three exposed.** `ssh-carga` and `contrasena-tesoreria`, through `boleteria`. `token-avisos`, through `boleteria > ssh-carga > sede/carga`. `clave-web` isn't: only `root` reads it. `sesion-tesoreria`, as it is on `notebook-nelida`, isn't either; see point 4.
2. **Revoke `token-avisos`, now,** before having the new one. At the radio there was no damage in sight and it was best not to cut. Here twelve fake messages go out every five minutes, and whoever pays doesn't get the money back with a change of key. That `avisador` has no record of them fits with the rest: someone else sends them, with a copy of the token. Isolating `boleteria` didn't stop them, because the copy was already outside.
   - **Revoking `ssh-carga` first** is tidy, and costs about twelve more messages.
   - **Creating and delivering first** costs even more: about twenty-four, and the intruder can also read the new one.
3. One possible order:

   | Time | Step |
   | --- | --- |
   | 10:25 | Revoke `token-avisos` |
   | 10:30 | Revoke `ssh-carga` |
   | 10:35 | Create `token-avisos` |
   | 10:40 | Deliver `token-avisos` |
   | 10:45 | Change `contrasena-tesoreria` |
   | 10:50 | Close Nélida's sessions |
   | 10:55 | Create and, at 11:00, deliver `ssh-carga` |

   `avisador` is down for **15 minutes**, from 10:25 to 10:40. It comes back just in time; just in case, someone announces the news about the outing some other way, such as the web page or a sign. Changing the treasury password before the token is valid too, and adds five minutes of cut for each step that is brought forward. What can't happen is delivering the new token before revoking `ssh-carga`.
4. **Yes: close them all, after changing the password.** The session on Nélida's laptop wasn't read. But with `contrasena-tesoreria` the intruder could have opened another, and that one isn't in the table.
5. One possible entry, noted a minute later:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2027-08-02T10:25:00Z,2027-08-02T10:26:00Z,bruno,decision,Revoke token-avisos and leave avisador stopped until it is given another. Review at 10:40,"Twelve fake messages go out every five minutes and some people may pay. Nélida authorised it in writing",messages received since 9:40,
   ```

6. **That it isn't enough.** Whoever copied it has it, and `sede` still accepts it until it is revoked there. Besides, deleting a file changes the machine that has to be examined afterwards.

## The reason that was missing in the second reading

**The new password doesn't close the sessions that were already open.** And it goes in that order because, if they are closed before, another is opened with the old password.

## The workshop in the third reading

**First, revoke `token-tienda`:** people are paying now, and that isn't undone with a new key. **Before delivering the new token, revoke `ssh-horno`:** otherwise, the intruder reads it on the server. **In the log,** a `decision` entry saying that the listings are stopped, since when, who authorised it, why and when it is reviewed; and at the end, how many minutes they were down. Revoking `ssh-horno` first also closes everything, and costs the minutes the token goes on working.
