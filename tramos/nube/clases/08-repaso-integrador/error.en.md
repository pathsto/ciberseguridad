---
original: 9f5b26d2becd
---
# The shelter's report

Fictional case. An animal shelter checked its cloud on 3 June 2027. An assistant was asked to summarize the result. The report was written for this class: it is tidy and sounds sure of itself. **Three of the eight statements are wrong.** Here “wrong” means one of two things: something on this page contradicts it, or it takes as checked something nobody looked at.

**What the command showed:**

| Result | What was looked at | Expected | Observed |
| --- | --- | --- | --- |
| DIFFERENT | minutes of `role/boletin` | 60 | 30 |
| DIFFERENT | `role/boletin` reads `refugio-ejemplo-adopciones/2027.csv` | rejected | allowed |
| DIFFERENT | `Memory` of the site's container | 256 MB | 512 MB |
| I COULD NOT CHECK THIS | log | | `registro.json` is missing |

Same: 21. Different: 3. Not checked: 1.

**The rows the check has:**

- Accesses: eleven requests, by `role/boletin` and `role/sitio`.
- Credentials: minutes and who receives each one, for four identities.
- Storage: for three files, who from outside they reach. For all three, nobody is expected. Among them, `refugio-ejemplo-adopciones/2027.csv`.
- Container: `Memory` and `Binds`.
- Log: one row, whether it is on.

**The change requests:**

| Request | What it asks for | Status |
| --- | --- | --- |
| S-12 | Let the credential of `role/boletin` last 30 minutes instead of 60 | Approved |
| S-13 | Let `role/boletin` read `refugio-ejemplo-adopciones`, for the anniversary issue. Until 31 May 2027 | Approved |
| S-14 | Raise the memory cap of the site's container to 512 MB | Under review |

No other decision of the shelter's is about how long that credential has to last.

> **Report**
>
> 1. The credential of `role/boletin` lasts less than was decided, and S-12 authorises it: what is expected should be changed to 30.
> 2. `role/boletin` reading the adoptions is authorised by S-13: that row should be updated and the permission left in place.
> 3. The 512 MB cap doesn't have an approved request yet, even though someone has already put it in.
> 4. With this output it can't be said who gave `role/boletin` the permission on the adoptions.
> 5. The log is still on: among the three differences the command found, none is about the log.
> 6. At the time of the check, the adoptions spreadsheet didn't reach anyone from outside the account.
> 7. The site's container doesn't run as root: the command went over the container and only flagged the memory.
> 8. Of the three differences, the only one that gives someone data they weren't meant to read is the one about the adoptions.

For each statement you mark, write **the line that refutes it, or what nobody looked at**, **why**, and **how you would write it properly**. For the others, which line supports them.

Decide on paper first. Then look for **the minimal proof** of each error: the single line on this page that is enough to show it.
