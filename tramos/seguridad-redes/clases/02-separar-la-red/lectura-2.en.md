---
original: a6fcc6bb2856
---
# Separating without cutting off the work

## Start with the tasks

The workshop’s safest network would be one where nobody talks to anybody. It would be no use for tuning a piano either. That’s why you start with what has to keep working. You need an **inventory**, the list of hosts with their use and their owner, and the tasks written as arrows:

- `agente -> agenda 443`: propose appointments.
- `mostrador -> agenda 443`: see the appointments.
- `mostrador -> facturas 443`: take payments.

With that you build the **zones**, which are groups of hosts with a control at the edge. In this class each zone is a subnet, and the control is the router’s rules.

1. **Separate** the hosts that don’t share any task.
2. **Allow** only the arrows on the list, with their port.
3. **Repeat the count** from the host that worries you.
4. **Check the tasks**, one by one. If one was cut off, the plan is no good, even if the count looks right.

`agenda` and `facturas` shared a subnet without needing each other. So did `agente` and `mostrador`. With each one in its own zone and those three rules, only `agenda` can be reached from `agente`. We went from three hosts to one, and the three tasks still work.

You can’t go any lower: the agent needs the calendar. What stays within reach because of a task is protected in another way, for example with an account that reads and proposes appointments and can’t delete them.

## Who opens the connection

The workshop adds a host, `copias` (backups), which keeps a backup of the calendar every night. It’s in its own zone. The backup can be made in two ways:

| | Who opens the connection | Rule | Reached from `agente` |
| --- | --- | --- | --- |
| A | `agenda` sends the backup | `agenda -> copias 22` | `agenda` and, through it, `copias` |
| B | `copias` fetches it | `copias -> agenda 22` | `agenda` |

The data travels the same way in both: from `agenda` to `copias`. What changes is who starts. In A, whoever takes over the calendar has an open path to the backups, exactly what you were going to need to recover it. Having put `copias` in another zone wasn’t enough: the rule joins them again.

**Complete a reason.** Finish the sentence on your sheet: “In B, whoever takes over `agenda` can’t start a connection to `copias`, because…”.

## What fetching it costs

B isn’t free:

- **`copias` becomes a more sensitive host.** It can open a connection to each server it backs up. Whoever takes it over gets to all of them. You have to watch who can reach it.
- **It brings back what it finds.** If someone ruined the calendar in the afternoon, that night `copias` fetches the ruined calendar. That’s why several versions are kept, and the new one doesn’t overwrite the previous one.
- **It reads what it’s sent by a host that may have fallen.** Not receiving connections takes one path away from an attacker. It doesn’t make a flaw in the backup program impossible.

## Not everything weighs the same

The count gives a number and also a list. Look at both. Reaching three counter computers may matter less than reaching a single one that keeps the backups. Before comparing two plans, write down which host must not be reached.

> **Source:** separating the systems that don’t need to communicate, and not trusting from the outset what comes from inside, from point 6 of [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), by the UK’s National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). That each access is given with the least permission the task needs, from §2.1, point 3, of NIST’s [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), in the public domain in the United States. Changes: paraphrased. The case, the four steps and the comparison of the two backups are our own.
