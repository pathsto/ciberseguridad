# Qué mira el programa antes de mover

## Subir: que exista, y que haya lugar

El programa hace dos preguntas, en este orden:

1. **¿Cita un evento que existe?** Un evento es un renglón que un sistema anotó cuando algo pasó. Si no existe, la alerta se queda donde estaba.
2. **¿Queda lugar en el tope?** Si queda, va arriba. Si no, no se mueve y pasa a la lista **esperan lugar**.

Es poco, a propósito. No se comprueba si el evento es grave: eso lo ve en un rato quien abre la alerta.

El orden importa. Un pedido sin evento no ocupa lugar ni va a la lista de espera.

## Bajar: que se compruebe todo

Recordatorio: una **afirmación** lleva un texto, un tipo (hecho, ausencia o deducción) y su evidencia, y el programa comprueba la evidencia, no la frase. Un hecho cita un registro, un campo y su valor. Una ausencia dice qué se buscó, dónde y en qué horas; vale si la búsqueda da cero y no faltan datos de ese rato. Una deducción no se comprueba así: su estado es «para revisar».

Para bajar una alerta tienen que cumplirse **las tres**:

1. **Trae al menos una afirmación.**
2. **Todas** quedan comprobadas. «Para revisar» no es comprobada.
3. **Cada una habla de esta alerta:** nombra su equipo o su cuenta.

La primera parece de más. Pero «¿están todas comprobadas?» da que sí cuando no hay ninguna. En Python, `all([])` da `True`. Un pedido sin nada pasaría el control más exigente.

Si algo falla, la alerta queda en su lugar de la cola, con el motivo anotado. Si pasa, sale de la cola y entra en la lista de **bajadas**. No está cerrada: falta que la revise una persona.

## Comprobada no quiere decir bien bajada

Caso ficticio, el del teleférico. El agente baja T-2 y dice: «Es la cuenta del reloj, que falla siempre». Cita dos hechos:

- el evento 31, `cuenta` = reloj;
- el inventario, sobre la cuenta reloj: `uso` = marcar la hora de cada viaje.

Los dos son ciertos y hablan de T-2. El programa la baja. Quien abre los registros enteros ve algo más: los intentos llegaron desde una dirección de afuera, y el reloj está en la sala de máquinas. Los hechos eran ciertos y la alerta importaba. El agente contó lo que apoyaba su idea y **no contó el resto**.

Ninguna regla de este tipo puede frenarlo, porque mira lo que se citó. Lo que hacen las reglas es que T-2 esté en una lista corta y no perdida al fondo de una larga.

## Contar no alcanza

Al terminar, tienen que estar las mismas alertas que al empezar, **una vez cada una**, entre la cola, las bajadas y las cerradas. Sumar no alcanza: si una se perdió y otra quedó repetida, el total da igual.

También tiene que haber un motivo en cada pedido, incluidos los que no se hicieron. Sin eso no se puede revisar después por qué se movió algo.

## Uno para completar

El agente del teleférico pide bajar T-7, un aviso del equipo `boletería`. Trae dos afirmaciones:

- un hecho comprobado: el evento 40, del equipo `boletería`, dice `resultado` = correcto;
- una ausencia: no hubo fallas en `boletería` de 09:00 a 12:00. La búsqueda da cero. Ese día no llegaron datos de ese equipo entre las 10:30 y las 11:00.

Completá en tus notas: «La primera afirmación… La segunda… T-7 termina en…, con el motivo…».

> **Fuentes:** pedir más para descartar que para escalar, del §V.A de [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/abs/2610.10608), de Tsegai, Kantchelian, Yao y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Anotar lo que se hace con cada alerta, para que ninguna se descarte sin un buen motivo, de «Triage quality» en [Building a Security Operations Centre](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, resumen y aplicación a los pedidos de un agente. Las reglas y el caso son propios.
