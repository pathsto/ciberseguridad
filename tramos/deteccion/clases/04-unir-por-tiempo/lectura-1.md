# «Cerca» necesita un número (8 min)

«Falló varias veces y al rato entró». Contado así, cualquiera asiente. Para buscarlo en un registro hay que decir cuántas son «varias» y cuánto dura «al rato».

**Caso ficticio.** Un vivero quiere un aviso cuando haya **tres ingresos fallidos y después uno correcto, de la misma identidad, en cinco minutos**. Ese tiempo es el **plazo**. Estos son ocho ingresos de una mañana, en hora UTC. `F` es fallido y `C`, correcto:

```text
Marga   F 08:57:20   F 08:58:40   F 09:00:10   C 09:01:00
Dino    F 09:10:00   F 09:12:30   F 09:14:20   C 09:16:00
```

Cada renglón junta lo que hizo una **identidad**: una persona, un servicio o un agente. Un registro no guarda identidades, guarda nombres de cuenta, y la misma persona puede ser `marga` en un sistema y `m.soto` en otro. Por eso, antes de unir por tiempo, se usa una tabla que dice de quién era cada nombre en esa fecha.

## Pararse en el final y mirar para atrás

La secuencia termina en el ingreso correcto. Conviene empezar por ahí:

1. **Marga entró a las 09:01:00.** Cinco minutos antes eran las 08:56:00.
2. **¿Qué fallos suyos hay entre las 08:56:00 y las 09:01:00?** Los tres.
3. Son tres y vinieron antes. **Avisa.**

Con Dino, igual:

1. Entró a las 09:16:00. Cinco minutos antes eran las 09:11:00.
2. El fallo de las 09:10:00 quedó afuera. Adentro hay dos.
3. **No avisa.** Entre el primer fallo y el ingreso pasaron seis minutos.

Ese tramo que se mira hacia atrás se llama **ventana** (*window*). Hay una por cada ingreso correcto, y se mueve con él.

## Lo que hace el reloj de pared

Hay un atajo tentador: agrupar por hora, de 08:00 a 08:59, de 09:00 a 09:59, y buscar grupos con tres fallos y un ingreso correcto.

| Identidad | Hora | Fallidos | Correctos | ¿Avisa? |
| --- | --- | --- | --- | --- |
| Marga | 08 | 2 | 0 | No |
| Marga | 09 | 1 | 1 | No |
| Dino | 09 | 3 | 1 | Sí |

Da justo al revés. El cambio de hora partió en dos la secuencia de Marga, que duró menos de cuatro minutos. Y a Dino le alcanzó con estar en la misma hora, aunque se pasó del plazo.

El reloj pone el corte donde quiere él. Agrupar así sirve para contar cuánto pasó en cada hora. Para saber si dos cosas pasaron cerca, el corte tiene que salir de los propios eventos.

> **Fuente:** la especificación de Sigma, un formato abierto para escribir reglas, avisa del mismo problema: si un sistema solo reconoce períodos fijos, se pierden los casos que empiezan en una hora y terminan en la siguiente. Adaptado de [Sigma Correlation Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html), del Proyecto Sigma, dominio público. Cambios: paráfrasis en español y ejemplo propio.

## Tres cosas que se escriben antes de buscar

- **El borde.** Si el primer fallo pasó exactamente cinco minutos antes, ¿entra? En esta clase, sí. Podría decidirse lo contrario; lo que no puede pasar es enterarse después.
- **El orden.** Tienen que ser fallos y **después** un ingreso. Uno correcto seguido de tres fallos es otra historia.
- **Lo que pasa en el medio.** Acá, un ingreso correcto intermedio no vuelve la cuenta a cero.

Y una que se escribe siempre: qué **no** dice el aviso. Tres fallos y un ingreso pueden ser alguien que probó claves hasta acertar, o alguien que se acordó de la suya al cuarto intento. La regla encuentra la secuencia. El motivo hay que investigarlo.
