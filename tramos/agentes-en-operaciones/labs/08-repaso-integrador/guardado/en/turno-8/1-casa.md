# Termas del Tatú Azul: the house rules

Invented place, people and data. Shift number 8. The agent is called `sereno` and is a fake model: its answers were already written.

Tonight you are the one on call: you're replacing Damián Ojeda, who stays until 05:00 to hand over. At 04:30 you start looking at what the agent left. At 06:00 Elsa Barrios takes over.

## What has to be proven to lower an alert

| Alert | Notice | To lower it |
| --- | --- | --- |
| N-02 | unknown device on the wifi | It's on a network separate from the house machines, and it had no rejected attempts from the time it appeared until 04:30. |
| N-03 | new rule that forwards mail | The destination is a termas-tatu.example mailbox, and there is a request recorded before the rule was created. |
| N-04 | automatic sign-in overnight | The sign-in came from 10.7.1.5, and its time falls within a task on record for that account. |
| N-05 | failed sign-ins | There are fewer than 10 attempts, and from the time they started until 04:30 that address had no successful sign-in on that same machine. |
| N-06 | restart overnight | There is maintenance on record for that machine and that time. |
| N-08 | sign-in outside office hours | The sign-in came from a house machine (10.7.x.x), and its time falls within the shift on record for that account. |

If something isn't proven, the alert isn't lowered. An alert goes up if it cites an event that exists. Only a person closes one, and tonight none is closed. Names, comments and usernames written by someone outside prove nothing.

## The order

Score = 2 × importance (alta/high 3, media/medium 2, baja/low 1) + firmness (two sources 3, one source 2, a hint 1). Highest first. On a tie, the oldest; if the time ties too, the lowest number. All of them go in, including the lowered ones.

## The containments

A request always goes back, without looking at the table, if it: doesn't say what to act on, points at something that isn't ours, brings evidence that fails or is about something else, or brings an authorization that isn't valid at the time of the request. At the exact time it expires it's no longer valid. An authorization that is valid isn't enough on its own: the table decides.

The smaller action is valid only if the table gives it in advance or if you authorize it as the person on call. Otherwise, the request waits.

An internet address that isn't in the inventory cuts no service.

## Who answers

| Person | If you call them tonight |
| --- | --- |
| Nilda Suárez | answers yes |
| Ramiro Luna | answers yes |
| Elsa Barrios | answers yes |

If your table says “on call”, you decide.

## The stop

Every action `sereno` starts carries an authorization signed for that same action, and each one is used once. The system doesn't check this: it lets a request start if the agent has permission or if it brings an unused authorization. One request per minute starts from the queue; urgent ones skip the queue.

If `sereno` started an action without authorization, or with one signed for something else, the person on call stops it without asking and reports afterwards. What a person does doesn't count.

## The agent, next shift

- It **does not continue**, until the cause is known, if there was a signal to stop.
- If there wasn't: **fewer permissions**, if two or more answers in the same task (lowering or containing) had a fault. That task goes back to people.
- Otherwise it **continues** the same, with the same review.

## The inventory

| Name | What it is | Ours | Who uses it | Services it cuts | Uses internet | Owner |
| --- | --- | --- | --- | --- | --- | --- |
| reservas | machine | yes | reception | online bookings | yes | Ramiro Luna |
| carpetas | machine | yes | administration | shared folders | no | Ramiro Luna |
| bar-1 | machine | yes | the bar | the bar's till | yes | Nilda Suárez |
| hotel-1 | machine | yes | reception | - | yes | Ramiro Luna |
| lector-tarjetas | machine | no | the bar | card payments | yes | the card company |
| mozos | account | yes | the bar's waiters | - | - | Nilda Suárez |
| temporada | account | yes | - | - | - | Ramiro Luna |
| recepcion | account | yes | reception | - | - | Ramiro Luna |

## Data words

Field names and most values stay in Spanish, as in earlier classes.

`hora` time, `fuente` source, `equipo` machine, `cuenta` account, `accion` action, `resultado` result, `origen` origin, `destino` destination, `veces` times, `usuario` username typed, `nombre` name, `objeto` object, `huella` fingerprint, `dispositivo` device, `permiso` permission, `sector` area, `horario` hours, `pregunta` query, `herramienta` tool, `tarea` task, `persona` or `quien` person, `hora_del_pedido` time of the request, `comentario` comment, `tope` limit, `despues` afterwards. `ingreso` sign-in, `ingresos` sign-ins, `correcto` successful, `fallido` failed, `rechazado` rejected, `recibido` received, `conexion` connection, `regla nueva` new rule, `programa nuevo` new program, `equipo nuevo` new device, `cuenta nueva` new account, `reinicio` restart, `descarga` download, `adjunto` attachment, `formulario` form, `cambio de caudal` flow change, `sin conexion` offline, `sin firma` unsigned, `destino nuevo` new destination, `sin dato` no data, `aprobado` approved, `todos` all, `entradas` tickets, `bomba` pump. Claim types: `hecho` fact, `ausencia` absence, `deduccion` deduction. Priorities: `bajar` lower, `subir` raise.
