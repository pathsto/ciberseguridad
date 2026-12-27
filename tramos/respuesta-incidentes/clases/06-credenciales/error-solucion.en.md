---
original: 08bdbd81e712
---
# Solution: the summary for Marta

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The service's token is still open.** **Evidence:** in `p04`, “the intruder reads the new one: token-servicio”, and in the access test, “token-servicio OPENS pagina”. It is true that the old one was revoked and that the service didn't stop; what fails is “settled”. **Smallest test:** read those two lines, or run the same plan with `revoke ssh-ivan` in first place: the reading in `p04` disappears and the token opens nothing. **What was needed:** looking at what can be used to read the place where the new one is delivered. Now another one has to be created, delivered, and this one revoked.

**5. The cut wasn't what protected the new token.** **Evidence:** the token was delivered in `p09`, and `ssh-ivan` had been revoked since `p07`. That prevented it from being read, with or without a cut. **Smallest test:** take `revoke token-agente` out of `p06` and put it after `deliver token-agente`. The agent goes to 0 minutes and the token doesn't open anything for the intruder either. **What was needed:** when there are two steps before a good result, asking what happens if one is removed.

**7. The test says how things are now, not what happened before.** **Evidence:** “clave-copias opens nothing” is from 15:10. Until `p14`, at 15:05, the old one worked, and it was on `edicion`. No line says whether anyone used it. **Smallest test:** look for the accesses in the logs of `copias`, and see how far back they go. If there is nothing, you write “none was found”, not “nobody”. **What was needed:** separating what was tested from what isn't known.

## The ones that hold and look like them

- **1** is correct. The password was changed in `p01` and the sessions were closed in `p02`. The other way round, the intruder would have opened another.
- **3** is correct: “loses access” in `p06` and “gets access back” in `p09`.
- **4** looks like 2, because the two tokens are kept in the same place. The difference is the time: the service's was delivered with `ssh-ivan` alive, and the agent's, afterwards.
- **6** is correct: “Lucía, on the panel… Down: 0 min”. Changing a password hands over the new one in the same step.
- **8** is correct: from `p07`, at 14:30, to `p11`, at 14:50. In between, `p09` delivered the token: Iván uses `servidor`'s keyboard.
- **9** is correct, and the inventory says so. What counts is which account you go into the machine with.
