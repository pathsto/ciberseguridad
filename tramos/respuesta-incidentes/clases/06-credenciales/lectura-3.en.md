---
original: b01ee840de30
---
# In what order (8 min)

When there are several credentials to change, the order decides whether the intruder is locked out or takes the new ones as well.

## From where

The changes are made **from a machine that wasn't compromised**. If you create a key on the affected machine, whoever is there reads it right then, and you have swapped one exposed key for another.

**Isolating** a machine is disconnecting it from every network. It is done before, and it cuts the route the new ones would leave by. It doesn't bring back what was already copied: that is why, after isolating, you still have to change them.

## First, the one that reads others

Look at the route in the first reading. If a credential opens a place where others are kept, it goes before them:

> **Don't deliver a new key to a place the intruder can still read.**

At the music school, `token-avisos` is kept on `aulas`. If Yanina delivers the new token while `ssh-taller` works, the intruder goes back to `aulas` and reads it. First Yanina revokes `ssh-taller`, and then delivers the token.

Apart from that rule there are many good orders. Among them, it is best to close first whatever can do the most damage.

## To cut or not to cut?

Look at the damage, not the inconvenience:

- **No damage under way that you can see:** create, deliver and revoke. The service doesn't stop. Each minute with the old one alive still counts: it isn't left for tomorrow.
- **The damage goes on and can't be repaired:** revoke now, even if the service stops. A fake message that went out doesn't come back; a service that was down for fifteen minutes does.

Stopping a service may be the right thing. What isn't right is for it to stop **because nobody thought about the order**. If there is a cut, someone with permission decides it, and how long it lasted and why is noted.

At Radio Comunitaria Totoral, an invented organisation, Marta authorises cuts, and left it in writing that Iván can pause the agent without asking. An **agent** is a program that uses an AI model to choose steps and carries them out.

## How it is checked

“I've changed everything” isn't evidence. Three things are checked:

1. **You try to get in with each old credential, and it doesn't open.** Sessions too. You only try this on systems of your own.
2. **Whoever used it works with the new one.**
3. **What wasn't exposed stays the same.**

That test says how things are **now**. It doesn't say what happened before: to find out whether anyone used a key you have to look at the logs, and they may not be enough.

## How it is written down

In the **incident log**, the list of what was found out, decided and done. Its columns keep their Spanish names: number, time it happened, time it was noted, who, type, what, reason, evidence and which entry it corrects. The times go in UTC, the reference time that is the same everywhere, which is why they end in `Z`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-05-04T15:05:00Z,2027-05-04T15:06:00Z,yanina,accion,Revoke ssh-taller,"It opens aulas, where the new token is going to be kept",step 1,
5,2027-05-04T15:20:00Z,2027-05-04T15:21:00Z,yanina,accion,Change token-avisos,Delivered with ssh-taller already revoked. The messages didn't stop,steps 2 to 4,
```

`tipo` takes `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question). The last column is for the number of the entry being corrected.

## To decide without help

**Fictional case.** At a pottery workshop, someone got into the counter computer. It is already isolated. It held the key `ssh-horno`, which opens the server where a program keeps `token-tienda` and lists the pieces for sale. Right now, someone is using that token to list pieces that don't exist, and people are paying. Write on your sheet what you revoke first, what you revoke before delivering the new token and what you note about the cut. The answer is at the end of the practice solution.

## To take away

- A credential is exposed if it could be read, and also if it can be read with another exposed one.
- Deleting it from a file doesn't disable it. It is revoked at the door that accepts it.
- You change them from a clean machine, and first the one that lets others be read.
- Password and then sessions. Create, deliver and revoke, unless the damage goes on: then you cut, and note it.

> **Source:** that after an incident you have to look at which keys the intruder reached and change the ones that need it, from “Compromised Data” and “Apply Additional Mitigations” in [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrase. The delivery rule, the criteria for cutting, the log and the cases are our own.
