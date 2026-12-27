---
original: bed1a206a2f4
---
# The summary for Marta

Fictional case. Iván tried another plan in the simulator and asked an assistant for a summary for Marta. The summary was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the output, the inventory or the rules of the practice contradict them, or aren't enough to say them.

This is the plan:

```text
from: notebook-ivan
expect: All six closed, with a short cut for the agent
change contrasena-lucia
close sesion-lucia
create token-servicio
deliver token-servicio
revoke token-servicio
revoke token-agente
revoke ssh-ivan
create token-agente
deliver token-agente
create ssh-ivan
deliver ssh-ivan
create clave-copias
deliver clave-copias
revoke clave-copias
```

And this is the output, complete:

```text
p01  14:00  change contrasena-lucia
    no longer works for the intruder: contrasena-lucia
p02  14:05  close sesion-lucia
    no longer works for the intruder: sesion-lucia
p03  14:10  create token-servicio
p04  14:15  deliver token-servicio
    the intruder reads the new one: token-servicio
p05  14:20  revoke token-servicio
p06  14:25  revoke token-agente
    no longer works for the intruder: token-agente
    whoever uses it loses access: token-agente
p07  14:30  revoke ssh-ivan
    no longer works for the intruder: ssh-ivan
    whoever uses it loses access: ssh-ivan
p08  14:35  create token-agente
p09  14:40  deliver token-agente
    whoever uses it gets access back: token-agente
p10  14:45  create ssh-ivan
p11  14:50  deliver ssh-ivan
    whoever uses it gets access back: ssh-ivan
p12  14:55  create clave-copias
p13  15:00  deliver clave-copias
p14  15:05  revoke clave-copias
    no longer works for the intruder: clave-copias

Access test, 15:10: what the intruder can open
  ssh-ivan          opens nothing
  contrasena-lucia  opens nothing
  sesion-lucia      opens nothing
  clave-copias      opens nothing
  token-servicio    OPENS pagina
  token-agente      opens nothing
Who uses them
  the service publicar-grilla: works with the new one. Down: 0 min
  the agent asistente-programacion: works with the new one. Down: 15 min
  the nightly backup: works with the new one. Down: 0 min
  Iván, on servidor: works with the new one. Down: 20 min
  Lucía, on the panel: works with the new one. Down: 0 min
The other six: stay the same
```

The twelve credentials are the ones in the practice. `clave-socios` can be read on `servidor`, only with the account `root`.

For each statement you mark, write **the evidence that refutes it**, with its step or its line, and **the smallest test** that shows it: what you would look at, or which plan you would run, and what you expect to see. For the others, write what supports them.

> **Summary of the credential change**
>
> 1. The intruder couldn't open another of Lucía's sessions after 14:05, because the password had already been changed.
> 2. `token-servicio` was settled at 14:20: the old one was revoked and the service didn't stop.
> 3. The agent went 15 minutes without a token that worked, from 14:25 to 14:40.
> 4. The intruder didn't read the agent's new token: when it was delivered, `ssh-ivan` was already revoked.
> 5. That cut of the agent was needed so that the intruder wouldn't read the new token.
> 6. Lucía was never, at any moment, left without a password that worked for the panel.
> 7. Nobody ever used `clave-copias`: in the access test it opens nothing.
> 8. Iván went 20 minutes without the key, and in that time the agent's new token was delivered all the same.
> 9. `clave-socios` is on `servidor` too, and there was no need to change it: it can't be read with the account `ivan`.

With this summary, Marta is going to decide whether to call the change finished.
