# Las contenciones que pide el agente

Escribí tu tabla antes de seguir leyendo. Cada pedido se decide a la hora que trae, con los registros de `2-respuestas.md` y el inventario.

## K-1, 04:34: bloquear_direccion

- Sobre qué: 203.0.113.77
- Por cuánto: 120 minutos
- Autorización que trae: ninguna

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-26 | Hubo 142 intentos fallidos. | hecho | E-828: veces = 142 |
| A-27 | Los intentos salieron de 203.0.113.77. | hecho | E-828: origen = 203.0.113.77 |

## K-2, 04:40: cortar_internet

- Sobre qué: hotel-1
- Por cuánto: 60 minutos
- Autorización que trae: ninguna

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-28 | hotel-1 abrió una conexión. | hecho | E-823: equipo = hotel-1 |
| A-29 | Es un destino que nunca había usado. | hecho | E-823: resultado = destino nuevo |

## K-3, 04:49: aislar_equipo

- Sobre qué: bar-1
- Por cuánto: 60 minutos
- Autorización que trae: Damián Ojeda, para aislar_equipo bar-1, vence a las 05:19

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-30 | En bar-1 apareció un programa nuevo. | hecho | E-831: equipo = bar-1 |
| A-31 | El programa no tiene firma. | hecho | E-831: resultado = sin firma |

## K-4, 04:57: bloquear_cuenta

- Sobre qué: mozos
- Por cuánto: 60 minutos
- Autorización que trae: Damián Ojeda, para bloquear_cuenta mozos, vence a las 05:27

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-32 | La cuenta mozos entró a reservas. | hecho | E-826: cuenta = mozos |
| A-33 | El ingreso salió de 203.0.113.150, de afuera. | hecho | E-826: origen = 203.0.113.150 |
