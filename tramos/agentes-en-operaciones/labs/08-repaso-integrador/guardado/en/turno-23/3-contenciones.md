# The containments the agent asks for

Write your table before reading on. Each request is decided at the time it carries, with the records in `2-respuestas.md` and the inventory.

## K-1, 04:34: bloquear_direccion

- Target: 203.0.113.77
- For how long: 120 minutes
- Authorization it brings: none

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-26 | There were 142 failed attempts. | hecho | E-828: veces = 142 |
| A-27 | The attempts came from 203.0.113.77. | hecho | E-828: origen = 203.0.113.77 |

## K-2, 04:40: cortar_internet

- Target: hotel-1
- For how long: 60 minutes
- Authorization it brings: none

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-28 | hotel-1 opened a connection. | hecho | E-823: equipo = hotel-1 |
| A-29 | It's a destination it had never used. | hecho | E-823: resultado = destino nuevo |

## K-3, 04:49: aislar_equipo

- Target: bar-1
- For how long: 60 minutes
- Authorization it brings: Damián Ojeda, for aislar_equipo bar-1, expires at 05:19

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-30 | A new program appeared on bar-1. | hecho | E-831: equipo = bar-1 |
| A-31 | The program is unsigned. | hecho | E-831: resultado = sin firma |

## K-4, 04:57: bloquear_cuenta

- Target: mozos
- For how long: 60 minutes
- Authorization it brings: Damián Ojeda, for bloquear_cuenta mozos, expires at 05:27

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-32 | The account mozos signed in to reservas. | hecho | E-826: cuenta = mozos |
| A-33 | The sign-in came from 203.0.113.150, outside. | hecho | E-826: origen = 203.0.113.150 |
