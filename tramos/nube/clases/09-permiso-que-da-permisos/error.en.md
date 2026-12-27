---
original: a9349cd45bac
---
# The shipyard's report

Fictional case. A shipyard that builds sailing boats keeps its clients' plans in AWS. An assistant was asked for a report: who can reach those plans. The report was written for this class: it is tidy and sounds confident. **Three of the nine statements are wrong.**

These are all the identities in the account, except the administrator's, with all their lines. The buckets have no policy of their own. “Reach” means with the five steps of the class: take, open, key, machine and write.

| Identity | Who can take it or use it | What its lines allow |
| --- | --- | --- |
| `user/greta` | Greta, from the technical office | Reading `astillero-ejemplo-planos/*` |
| `user/simon` | Simón, from maintenance | `iam:CreateAccessKey` on `user/sensor-*` |
| `user/otto` | Otto, from systems | `iam:UpdateAssumeRolePolicy` on `role/render` |
| `user/sensor-grua` | The crane's meter | Saving to `astillero-ejemplo-mediciones/*` |
| `role/web` | The container service | `ec2:RunInstances`, and `iam:PassRole` on `role/estaticos`, only towards EC2 |
| `role/estaticos` | EC2 | Reading `astillero-ejemplo-sitio/*` |
| `role/render` | EC2 | Reading `astillero-ejemplo-planos/*` |
| `role/turnos` | The container service | `iam:PassRole` on `*` |
| `role/calidad` | `user/greta` | `iam:PutRolePolicy` on `role/turnos` |

> **Report**
>
> 1. `user/greta` reads the plans with a permission of its own, without acting as anyone else.
> 2. `role/web` can create machines and give them a role, and even so it doesn't reach the plans.
> 3. `role/turnos` reaches the plans: it can give `role/render` to a machine.
> 4. `user/simon` can act as `user/sensor-grua`, and that path doesn't end at the plans.
> 5. `user/otto` doesn't reach the plans: its line doesn't allow reading them or taking a role.
> 6. By taking `role/calidad`, `user/greta` can change the permissions of `role/turnos`, and that doesn't make it act as that role.
> 7. If `role/archivo-planos` is created tomorrow, trusting EC2 and reading the plans, `role/web` still doesn't get there with its lines of today.
> 8. If `role/turnos` were given `ec2:RunInstances`, forbidding it to read the plans would be enough for it not to get there.
> 9. That `role/web` doesn't get there with the five steps says nothing about whoever can get into a machine already running with `role/render`.

For each statement you mark, write **the line or the trust policy that refutes it**, **why**, and **how you would write it properly**. For the others, what supports them.

Decide first on paper. Then look for **the smallest proof** of each error. The account is in `astillero/nube.json`, in the lab, and your program can walk it:

```sh
python3 caminos.py tabla astillero
python3 caminos.py flechas astillero
```

One of the three is about something that hasn't happened yet: that one is proved with a rule from the class, not with the table.
