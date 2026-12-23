---
original: 320172e00bf7
---
# What Calesitas Tornavira decided

Fictional case. Malvina Roca, who runs the workshop, and you, who administer the machine, wrote this list. Each decision also says **what is left open**: what can change without asking anyone. Everything else is changed here first and on the machine afterwards.

The areas and the files keep their Spanish names, because the programs use them: `cuentas` is accounts, `claves` is keys, `servicios` is services, `tareas` is scheduled tasks, `versiones` is versions and `registros` is logs.

| No. | Area | What was decided | What is left open |
| --- | --- | --- | --- |
| 1 | cuentas | Malvina logs in with a terminal. Her password is locked: she uses her key. | Which shell she uses, among those in `/etc/shells` |
| 2 | cuentas | Dardo and Selva have an account with a terminal. Dardo has a password, because `sudo` asks for it. Selva’s is locked. | Which shell they use, among those in `/etc/shells` |
| 3 | cuentas | Elvio worked here until 31 May 2026. The account is kept closed: password locked and expired since 1 June. | Nothing |
| 4 | cuentas | Nobody else can log in, except the accounts you already had to administer the machine. The only account with UID 0 is `root`. | Nothing |
| 5 | sudo | Dardo can do one single thing as root: `systemctl restart agenda.service`. | The name of the file that holds the rule |
| 6 | sudo | The `sudo` group contains only the accounts you already used to administer the machine. | Nothing |
| 7 | claves | Each person logs in with one single key, the one in the table below. Elvio has none. | The comment at the end of each key |
| 8 | claves | Selva’s key is only good for viewing the agenda: `restrict,command="/usr/local/bin/ver-agenda"`. | Nothing |
| 9 | servicios | `agenda` is always running and starts with the machine. It uses the `agenda` account, gains no new privileges (`NoNewPrivileges=yes`) and sees the files as read-only (`ProtectSystem=strict`). | Nothing |
| 10 | servicios | The only services of our own are `agenda.service` and `copia-agenda.service`. | Nothing |
| 11 | tareas | `copia-agenda.timer` starts `copia-agenda.service` once a night, with the `agenda` account and the same limits as `agenda.service`. | The time, between 1:00 and 4:59 |
| 12 | tareas | The only cron task of our own is in `/etc/cron.d/tornavira`: it sets aside the week’s backup on Mondays at 6. No person has tasks of their own. | Nothing |
| 13 | versiones | `sudo`, `cron` and `systemd` are at the latest version Debian 13 offers. No package is held. | The version number |
| 14 | registros | The journal is kept on disk (`Storage=persistent`) for 90 days (`MaxRetentionSec=90day`), and `agenda` leaves something written there. | Nothing |
| 15 | archivos | Only root can change the program `/opt/tornavira/agenda.py`. | Nothing |

## The keys

| Account | Fingerprint | Limits |
| --- | --- | --- |
| `malvina` | `SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw` | No limits: write `sin límites` |
| `dardo` | `SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0` | No limits: write `sin límites` |
| `selva` | `SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c` | Those in decision 8 |

They are ECDSA P-384 keys, for now: P-384 isn’t post-quantum and they will have to be replaced.
