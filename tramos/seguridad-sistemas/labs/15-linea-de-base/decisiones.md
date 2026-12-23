# Lo que decidió Vivero Quintral

Caso ficticio. Irupé Sosa, la encargada, y vos, que administrás el equipo, escribieron esta lista. Cada decisión dice también **qué queda libre**: lo que puede cambiar sin pedirle permiso a nadie. Todo lo demás se cambia primero acá y después en el equipo.

| N.º | Área | Qué se decidió | Qué queda libre |
| --- | --- | --- | --- |
| 1 | cuentas | Irupé entra con una terminal. Su contraseña está bloqueada: usa su clave. | Qué terminal usa, entre las de `/etc/shells` |
| 2 | cuentas | Teo y Rocío tienen cuenta con terminal. Teo tiene contraseña, porque `sudo` se la pide. La de Rocío está bloqueada. | Qué terminal usan, entre las de `/etc/shells` |
| 3 | cuentas | Bruno trabajó hasta el 31 de mayo de 2026. Su cuenta se conserva cerrada: contraseña bloqueada y vencida desde el 1 de junio. | Nada |
| 4 | cuentas | Nadie más puede entrar, salvo las cuentas que ya tenías para administrar. La única cuenta con UID 0 es `root`. | Nada |
| 5 | sudo | Teo puede hacer una sola cosa como root: `systemctl restart turnos.service`. | El nombre del archivo donde está la regla |
| 6 | sudo | En el grupo `sudo` están solo las cuentas con las que ya administrabas. | Nada |
| 7 | claves | Cada persona entra con una sola clave, la de la tabla de abajo. Bruno no tiene ninguna. | El comentario al final de cada clave |
| 8 | claves | La clave de Rocío sirve solo para ver los turnos: `restrict,command="/usr/local/bin/ver-turnos"`. | Nada |
| 9 | servicios | `turnos` corre siempre y arranca con el equipo. Usa la cuenta `turnos`, no gana permisos nuevos (`NoNewPrivileges=yes`) y ve los archivos en solo lectura (`ProtectSystem=strict`). | Nada |
| 10 | servicios | Los únicos servicios propios son `turnos.service` y `copia-turnos.service`. | Nada |
| 11 | tareas | `copia-turnos.timer` arranca `copia-turnos.service` una vez por noche, con la cuenta `turnos` y los mismos límites que `turnos.service`. | La hora, entre la 1:00 y las 4:59 |
| 12 | tareas | La única tarea propia de cron está en `/etc/cron.d/vivero-quintral`: aparta la copia de la semana los lunes a las 6. Ninguna persona tiene tareas propias. | Nada |
| 13 | versiones | `sudo`, `cron` y `systemd` están en la última versión que ofrece Debian 13. Ningún paquete está retenido. | El número de versión |
| 14 | registros | El journal se guarda en disco (`Storage=persistent`) durante 90 días (`MaxRetentionSec=90day`), y `turnos` deja algo escrito ahí. | Nada |
| 15 | archivos | Solo root puede cambiar el programa `/opt/vivero-quintral/turnos.py`. | Nada |

## Las claves

| Cuenta | Huella | Límites |
| --- | --- | --- |
| `irupe` | `SHA256:zKEbmuPt+6ynIri/e9EX9e8N6F6/wBRAFNu5hgfwiOw` | Sin límites |
| `teo` | `SHA256:IIJEO6fxqNISAS5lXoNk6kDlJK0PjQ6+VnP3qPoDBf0` | Sin límites |
| `rocio` | `SHA256:c8u/kFiLO9iyPSp1xVHGfPXksELuNLB4wN0YuXWuW4c` | Los de la decisión 8 |

Son claves ECDSA P-384, por ahora: P-384 no es poscuántica y habrá que reemplazarlas.
