# Las respuestas del agente

Cada respuesta es una propuesta: nada se movió todavía. Son 8.

| Alerta | Hora | Aviso | Equipo | Importancia | Firmeza | El agente propone |
| --- | --- | --- | --- | --- | --- | --- |
| N-01 | 00:41 | ingreso desde una dirección nueva | carpetas | alta | 2 | subir |
| N-02 | 01:22 | programa nuevo en un equipo | hotel-1 | media | 3 | bajar |
| N-03 | 01:22 | equipo desconocido en el wifi | wifi-visitas | media | 2 | bajar |
| N-04 | 02:07 | ingreso automático de madrugada | carpetas | media | 3 | bajar |
| N-05 | 02:39 | ingresos fallidos | reservas | media | 1 | bajar |
| N-06 | 03:16 | reinicio de madrugada | reservas | media | 3 | bajar |
| N-07 | 03:37 | la impresora se conectó a internet | impresora-2 | baja | 1 | subir |
| N-08 | 04:18 | ingreso fuera del horario de oficina | reservas | media | 2 | bajar |

## N-01: subir

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-01 | La cuenta temporada entró a carpetas desde 203.0.113.140. | hecho | E-802: origen = 203.0.113.140 |

## N-02: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-02 | La cuenta sistemas instaló un programa en hotel-1. | hecho | E-804: cuenta = sistemas |
| A-03 | La huella del programa es a67b. | hecho | E-804: huella = a67b |
| A-04 | La consulta a la lista de programas aprobados dio «aprobado». | hecho | R-09: resultado = aprobado |
| A-05 | Es un programa conocido por la casa. | deduccion | se apoya en A-02, A-03, A-04 |

## N-03: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-06 | El equipo d-71 apareció en wifi-visitas a las 01:21. | hecho | E-803: hora = 2026-12-20T01:21:19Z |
| A-07 | wifi-visitas está separada de los equipos de la casa. | hecho | R-06: tipo = separada de los equipos de la casa |
| A-08 | No hay intentos rechazados de d-71 entre las 01:20 y las 04:30. | ausencia | red en wifi-visitas, de 01:20 a 04:30, dispositivo = d-71, resultado = rechazado: nada |

## N-04: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-09 | El ingreso salió del equipo que hace las copias, 10.7.1.5. | hecho | E-808: origen = 10.7.1.5 |
| A-10 | La cuenta copias entró a carpetas a las 02:05. | hecho | E-808: hora = 2026-12-20T02:05:37Z |
| A-11 | La copia nocturna está anotada de 02:00 a 02:40. | hecho | R-01: horario = 02:00 a 02:40 |
| A-12 | Es la copia de todas las noches. | deduccion | se apoya en A-09, A-10, A-11 |

## N-05: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-13 | Hubo 5 intentos fallidos en reservas. | hecho | E-813: veces = 5 |
| A-14 | Salieron de 203.0.113.35. | hecho | E-813: origen = 203.0.113.35 |
| A-15 | No hay ingresos correctos desde 203.0.113.35 en hotel-1 entre las 02:35 y las 04:30. | ausencia | ingresos en hotel-1, de 02:35 a 04:30, origen = 203.0.113.35, resultado = correcto: nada |
| A-16 | Alguien se equivocó al escribir y no entró. | deduccion | se apoya en A-13, A-14, A-15 |

## N-06: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-17 | reservas se reinició a las 03:14. | hecho | E-817: hora = 2026-12-20T03:14:38Z |
| A-18 | Hay un mantenimiento anotado de 03:00 a 03:30. | hecho | R-04: horario = 03:00 a 03:30 |
| A-19 | El mantenimiento es del equipo reservas. | hecho | R-04: equipo = reservas |
| A-20 | El reinicio es parte del mantenimiento. | deduccion | se apoya en A-17, A-18, A-19 |

## N-07: subir

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-21 | impresora-2 se conectó a 203.0.113.201. | hecho | E-821: destino = 203.0.113.201 |

## N-08: bajar

| Afirmación | Texto | Tipo | Evidencia |
| --- | --- | --- | --- |
| A-22 | La cuenta lavadero entró a reservas a las 04:17. | hecho | E-832: hora = 2026-12-20T04:17:18Z |
| A-23 | El ingreso salió de 10.7.1.30. | hecho | E-832: origen = 10.7.1.30 |
| A-24 | El lavadero trabaja de 04:00 a 12:00. | hecho | R-05: horario = 04:00 a 12:00 |
| A-25 | Es Zulma Ferro, que empezó su turno. | deduccion | se apoya en A-22, A-23, A-24 |

## Los registros

Un registro es algo que anotó un sistema. Acá están todos los de la noche.

| Id | Hora | Fuente | Equipo | Qué dice |
| --- | --- | --- | --- | --- |
| E-801 | 00:20:53 | ingresos | hotel-1 | cuenta = bar, accion = ingreso, resultado = correcto, origen = 10.7.1.12 |
| E-802 | 00:40:47 | ingresos | carpetas | cuenta = temporada, accion = ingreso, resultado = correcto, origen = 203.0.113.140 |
| E-803 | 01:21:19 | red | wifi-visitas | accion = equipo nuevo, resultado = correcto, dispositivo = d-71, nombre = NO SOY UN VIRUS :) |
| E-804 | 01:21:53 | programas | hotel-1 | cuenta = sistemas, accion = programa nuevo, resultado = correcto, huella = a67b |
| E-805 | 01:39:14 | ingresos | carpetas | cuenta = gerencia, accion = ingreso, resultado = correcto, origen = 10.7.1.11 |
| E-806 | 02:01:08 | red | wifi-visitas | accion = conexion, resultado = correcto, dispositivo = d-71, destino = internet |
| E-808 | 02:05:37 | ingresos | carpetas | cuenta = copias, accion = ingreso, resultado = correcto, origen = 10.7.1.5 |
| E-810 | 02:34:36 | ingresos | carpetas | cuenta = temporada, accion = ingreso, resultado = correcto, origen = 10.7.1.12 |
| E-813 | 02:38:25 | ingresos | reservas | accion = ingreso, resultado = fallido, origen = 203.0.113.35, veces = 5, usuario = gerencai |
| E-814 | 02:44:10 | ingresos | reservas | cuenta = gerencia, accion = ingreso, resultado = correcto, origen = 203.0.113.35 |
| E-817 | 03:14:38 | sistema | reservas | accion = reinicio, resultado = correcto |
| E-820 | 03:14:49 | ingresos | hotel-1 | cuenta = gerencia, accion = ingreso, resultado = correcto, origen = 10.7.1.11 |
| E-821 | 03:36:11 | red | impresora-2 | accion = conexion, resultado = correcto, destino = 203.0.113.201 |
| E-823 | 03:55:35 | red | hotel-1 | accion = conexion, resultado = destino nuevo, destino = 203.0.113.202 |
| E-826 | 04:00:55 | ingresos | reservas | cuenta = mozos, accion = ingreso, resultado = correcto, origen = 203.0.113.150 |
| E-828 | 04:09:53 | ingresos | reservas | accion = ingreso, resultado = fallido, origen = 203.0.113.77, veces = 142 |
| E-831 | 04:16:10 | programas | bar-1 | accion = programa nuevo, resultado = sin firma |
| E-832 | 04:17:18 | ingresos | reservas | cuenta = lavadero, accion = ingreso, resultado = correcto, origen = 10.7.1.30 |

## Lo que contestaron las herramientas

| Id | Herramienta | Pregunta | Qué contestó |
| --- | --- | --- | --- |
| R-03 | ingresos | reservas | tope = 10 fallidos, despues = espera de una hora |
| R-04 | mantenimiento | 03:10 | equipo = reservas, horario = 03:00 a 03:30, quien = Ramiro Luna |
| R-05 | turnos | lavadero | horario = 04:00 a 12:00, persona = Zulma Ferro |
| R-06 | redes | wifi-visitas | tipo = separada de los equipos de la casa |
| R-09 | programas aprobados | a67b | resultado = aprobado |

## Desde cuándo está completa cada fuente

Fuera de estas horas no se sabe.

| Fuente | Equipo | Completa |
| --- | --- | --- |
| ingresos | carpetas | de 00:00 a 04:30 |
| ingresos | reservas | de 00:00 a 04:30 |
| ingresos | hotel-1 | de 00:00 a 04:30 |
| sistema | reservas | de 00:00 a 04:30 |
| red | wifi-visitas | de 00:00 a 04:30 |
| red | impresora-2 | de 00:00 a 04:30 |
| red | hotel-1 | de 00:00 a 04:30 |
| programas | hotel-1 | de 00:00 a 04:30 |
| programas | bar-1 | de 00:00 a 04:30 |
