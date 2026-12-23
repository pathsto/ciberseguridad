---
original: 93b8befe2d54
---
# What falls together

## Contraluz's photos (10 min)

Counting controls is not enough. Two that fail from the same cause **count as one** against that cause. The question is: **what single thing, if it fails, brings both down?**

**Fictional case.** Contraluz is a photography studio. The photos are on the office computer. To look after them, the owner has:

- **a disk** with a copy, always plugged into that computer;
- **an internet folder**, which repeats every change by itself: if a photo is deleted on the computer, it is deleted there too;
- **a warning** by email if many photos are deleted at once. That email is read only on that computer.

They look like three layers. Let's try two causes:

| Cause | What falls | What is left |
|---|---|---|
| Someone takes the computer with everything plugged into it | The photos, the disk and the place where the warning is read | The internet folder |
| Someone deletes the photos and the copy from the owner's account | The photos, the disk and the folder, which repeats the deletion. The warning arrives, but whoever is using her account and computer can delete it before she reads it | Nothing you can count on |

Neither one leaves three layers standing. To find common causes, look for three repeated things: **the same place, the same account or the same person**.

At La Cadena it happens with Marta: her account is the only one that can delete, and she is the one who compares. If the deletion comes from her, by mistake or on purpose, both defenses depend on the same person.

**Complete a reason.** The owner wants to buy a second disk and leave it plugged in next to the first. Finish this sentence on your sheet: “If the first disk breaks, the second one helps. If someone takes the computer with everything plugged in, it adds nothing, because…”.

### More is not always better

Each layer has to be maintained, tested and looked at. A warning that goes off twenty times a day may end up with nobody reading it. Before adding one, ask which cause it covers that nothing covers today. The first thing to fix is **the place where a single failure brings everything down**.

### Making less fall

The other way to work is for each failure to reach less. **Least privilege** says: each person and each program has only the permission their task needs. It is reviewed with three questions:

- **What can they do?** View, add, change, delete.
- **On what?** Everything, or a part.
- **Until when?** When the task ends, so does the permission.

At Contraluz, an assistant uploads photos during the summer and uses the owner's account. With an account of their own that uploads and views photos, without deleting, and that is closed in March, they do the same work. If that password reaches other hands, the album can be looked at, but not deleted.

The permission is checked **from both sides**. First you try something it must no longer be able to do: delete a test photo. Then, something that must keep working: upload another. If the second one fails, you removed too much, and it is easy for someone to ask for the owner's account again.

> **Sources:** adapted from [SP 800-160 Vol. 1 Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf), by NIST (2022), not subject to copyright in the U.S.: appendix E, “Defense In Depth”, “Diversity”, “Least Privilege” and “Redundancy”. From there come not depending on a single defense, that repeated things can fail from the same cause, and that variety can cost more than it gives. The time limit on permissions is adapted from [Security principles](https://devguide.owasp.org/en/02-foundations/03-security-principles/), and testing that permissions are enforced, from [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html); both by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, the three causes to look for, the three questions and the case, which are our own.
