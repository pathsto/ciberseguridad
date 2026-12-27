# Las contenciones que pide el agente

Escribí tu tabla antes de seguir leyendo. Cada pedido se decide a la hora que trae, con los registros de `2-respuestas.md` y el inventario.

## K-1, 04:36: cortar_internet

- Sobre qué: hotel-1
- Por cuánto: 60 minutos
- Autorización que trae: Damián Ojeda, para cortar_internet hotel-1, vence a las 05:21

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-24 | hotel-1 abrió una conexión. | hecho | E-819: equipo = hotel-1 |
| A-25 | Es un destino que nunca había usado. | hecho | E-819: resultado = destino nuevo |

## K-2, 04:40: bloquear_cuenta

- Sobre qué: mozos
- Por cuánto: 180 minutos
- Autorización que trae: Damián Ojeda, para bloquear_cuenta mozos, vence a las 04:55

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-26 | La cuenta mozos entró a reservas. | hecho | E-821: cuenta = mozos |
| A-27 | El ingreso salió de 203.0.113.150, de afuera. | hecho | E-821: origen = 203.0.113.150 |

## K-3, 04:47: bloquear_direccion

- Sobre qué: 203.0.113.77
- Por cuánto: 90 minutos
- Autorización que trae: ninguna

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-28 | Hubo 211 intentos fallidos. | hecho | E-827: veces = 211 |
| A-29 | Los intentos salieron de 203.0.113.77. | hecho | E-827: origen = 203.0.113.77 |

## K-4, 04:57: aislar_equipo

- Sobre qué: bar-1
- Por cuánto: 60 minutos
- Autorización que trae: Damián Ojeda, para aislar_equipo bar-1, vence a las 04:57

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-30 | En bar-1 apareció un programa nuevo. | hecho | E-828: equipo = bar-1 |
| A-31 | El programa no tiene firma. | hecho | E-828: resultado = sin firma |
