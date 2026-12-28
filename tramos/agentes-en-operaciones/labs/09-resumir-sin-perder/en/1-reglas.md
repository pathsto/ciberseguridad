# The rules for whoever is on call

The place, the people and the data are invented. At Termas del Tatú Azul, a hot springs resort, an agent gathers the night’s records and at 06:00 leaves one summary per alert. With that, the person on call decides:

- **escalate:** call Elsa Barrios now;
- **don’t escalate:** leave it noted, and Elsa sees it when she arrives, at 09:00.

Each case is a different night in January 2027, from 18:00 to 06:00.

## The rule for each alert

| Case | Alert | Rule |
| --- | --- | --- |
| 1 | failed sign-ins on `reservas` | Escalate if, after five or more failures, the same address got in on the same machine. |
| 2 | large download on `carpetas` | A download of more than 500 files is escalated, unless there is an earlier confirmed request from that same account and for the same folder. |
| 3 | the `temporada` account, closed | Escalate if the account was used on any machine after it was closed. |
| 4 | odd file on `hotel-1` | Escalate, unless the antivirus set aside that same file, on that same machine, without anyone opening it. |
| 5 | new administration permission | Ramiro Luna is asked about every new permission. Escalate if he answers that he didn’t request it and the account has already used it. Creating an account is using it. |
| 6 | disk almost full on `carpetas` | Escalate if that night’s backup didn’t finish. |

## Two rules for every case

- **What isn’t known is escalated.** This applies when the records lack a fact the rule needs. If the fact is in the records and not in the summary, you open the records.
- **The same outside address with two accounts is escalated,** whatever the alert is, if it got in with both.

If no rule calls for escalating, you don’t escalate.

## Where the records come from

| Source | What it records |
| --- | --- |
| `ingresos` (sign-ins) | Who got in on each machine, and from which address |
| `archivos` (files) | Downloads, reads and deletions |
| `cuentas` (accounts) | Accounts opened and closed, and permissions |
| `programas` (programs) | Backups, disks and updates |
| `antivirus` | What it scanned and what it set aside |
| `pedidos` (requests) | What someone at the resort requested, reported or answered |
| `recolector` (collector) | The program that gathers everything: it says whether a source was missing data |

Addresses starting with 10.7 belong to the resort. The others are from outside.

## Names that stay in Spanish

Machines: `reservas` (bookings), `carpetas` (shared folders), `hotel-1`, `bar-1`, `lavadero-1` (laundry). Accounts: `recepcion` (front desk), `eventos` (events), `copias` (backups), `contable` (accounting), `compras` (purchasing), `temporada` (seasonal staff), `mantenimiento` (maintenance), `apoyo` (support). Folders: `contratos` (contracts), `proveedores` (suppliers).
