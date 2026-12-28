---
original: 315be162b8a0
---
# Following the arrows to the end (7 min)

An arrow on its own isn't a problem. A program being able to take a role is often exactly what was decided. What matters is **where the path ends**, and a path can have several arrows that someone approved separately.

## How to walk it

You need an order, so as not to go round in circles or forget anyone. You keep two lists:

- **Reached:** the identities you have already got to, with the steps.
- **Pending:** the reached ones whose arrows you haven't looked at yet.

You start with a single identity in both. Then you repeat: take one out of pending, look at its arrows and, for each identity that is **not** among the reached ones, add it to both. You finish when nothing is pending. Then, for each one reached, you look at which data it reads.

## A worked case

**Fictional case.** A circus has these arrows. Only `role/liquidaciones` reads the wages.

- `role/afiches` --machine--> `role/funciones`
- `role/funciones` --take--> `role/liquidaciones`
- `role/liquidaciones` --take--> `role/funciones`
- `user/mila` --key--> `user/pantalla`

From `role/afiches`, the program that makes the posters:

| I take out | Its arrows | Reached | Pending |
| --- | --- | --- | --- |
| `afiches` | `funciones` | `afiches`, `funciones` | `funciones` |
| `funciones` | `liquidaciones` | plus `liquidaciones` | `liquidaciones` |
| `liquidaciones` | `funciones`, already there | the same ones | none |

It reaches the wages in two steps. Nobody gave it that: someone let it create the machine for the shows, and someone else gave that machine the payroll role. In the third row there is a loop. If you added `funciones` again, you would never finish.

## The step that doesn't lead to an identity

**Write** is different. It doesn't make you act as another identity: it changes what an identity can do. It is a way up only if you **already use** that identity, because it is you or because you reached it. Then the path ends at **any permission**.

If you write the permissions of an identity you can't use, you give power to it and not to yourself. This walk doesn't count that. It isn't harmless either: two people working together could take advantage of it, or whoever uses that identity could find themselves with permissions nobody decided. It is noted separately.

## A case to complete

Two lines appear in the same circus:

- `user/ivo` can take `role/taquilla`.
- `role/taquilla` allows `iam:PutRolePolicy` on `role/taquilla` and `role/funciones`.

| Question | Answer |
| --- | --- |
| Who does Ivo reach? | `role/taquilla`, with **take** |
| Can Ivo write the permissions of someone already in use? | … because … |
| And if the line named only `role/funciones`? | … because … |

Complete both on your sheet before going on.

To compare: in the second, yes, because by using `role/taquilla` Ivo writes the permissions of `role/taquilla`; the path reaches any permission. In the third, not with this walk, because Ivo doesn't reach `role/funciones`. It would give permissions to a role that someone else uses.

> **Source:** that someone without access to a more privileged account may be able to change a policy to give it to themselves, adapted from “Protect against privilege-escalation threats”, in [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: paraphrase. The walk, the tables and the circus are our own.
