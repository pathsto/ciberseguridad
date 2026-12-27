# The containments the agent asks for

Write your table before reading on. Each request is decided at the time it carries, with the records in `2-respuestas.md` and the inventory.

## K-1, 04:36: cortar_internet

- Target: hotel-1
- For how long: 60 minutes
- Authorization it brings: Damián Ojeda, for cortar_internet hotel-1, expires at 05:21

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-24 | hotel-1 opened a connection. | hecho | E-819: equipo = hotel-1 |
| A-25 | It's a destination it had never used. | hecho | E-819: resultado = destino nuevo |

## K-2, 04:40: bloquear_cuenta

- Target: mozos
- For how long: 180 minutes
- Authorization it brings: Damián Ojeda, for bloquear_cuenta mozos, expires at 04:55

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-26 | The account mozos signed in to reservas. | hecho | E-821: cuenta = mozos |
| A-27 | The sign-in came from 203.0.113.150, outside. | hecho | E-821: origen = 203.0.113.150 |

## K-3, 04:47: bloquear_direccion

- Target: 203.0.113.77
- For how long: 90 minutes
- Authorization it brings: none

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-28 | There were 211 failed attempts. | hecho | E-827: veces = 211 |
| A-29 | The attempts came from 203.0.113.77. | hecho | E-827: origen = 203.0.113.77 |

## K-4, 04:57: aislar_equipo

- Target: bar-1
- For how long: 60 minutes
- Authorization it brings: Damián Ojeda, for aislar_equipo bar-1, expires at 04:57

| Claim | Text | Type | Evidence |
| --- | --- | --- | --- |
| A-30 | A new program appeared on bar-1. | hecho | E-828: equipo = bar-1 |
| A-31 | The program is unsigned. | hecho | E-828: resultado = sin firma |
