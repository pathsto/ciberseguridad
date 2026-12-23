# Qué hacés mientras llamás (8 min)

Escalar lleva minutos: buscar el número, esperar que atiendan, contar el caso. Si el daño sigue mientras tanto, cada minuto cuenta. A veces hay algo que podés frenar vos.

## Tres preguntas

1. **¿Sigue pasando?** Si ya terminó, no hay nada que frenar. Frenar algo que terminó solo corta el trabajo de alguien.
2. **¿Está en la lista de lo que puedo hacer sin preguntar?** Esa lista se escribe antes, como los criterios.
3. **¿Se puede deshacer?** Tiene que haber un camino de vuelta, y tenés que saber cuál es.

Con tres «sí», primero frenás y después llamás. Si alguno es «no», llamás primero y contás qué hace falta.

Se puede deshacer no quiere decir que sea gratis. Una cuenta suspendida deja a alguien sin trabajar. Eso también se dice al llamar.

## Pausar un permiso

Un **agente de IA** es un programa que usa un modelo para decidir y dar pasos por su cuenta. En la organización de la práctica, cada tarea que se le encarga tiene un **permiso** con número. El programa mira, antes de cada paso, si ese permiso está activo.

**Pausar** el permiso frena al agente en ese punto. **Reanudar** lo deja seguir desde donde estaba. No se borró nada ni se cambió ninguna configuración: por eso sirve como primer paso.

Tiene límites, y van en la nota:

- **No devuelve nada.** Lo que el agente ya leyó, lo leyó.
- **Frena el programa, no la cuenta.** Si otra persona estuviera usando la clave del agente por su lado, la pausa no la afecta.
- **No explica qué pasó.** Eso se sigue investigando.

Pausar tampoco es **contener** el incidente entero, ni arreglarlo. Eso se ve en el tramo Respuesta a incidentes y forense digital.

## Para completar

**Caso ficticio.** Un planetario usa un agente que contesta reservas. Quien atiende las alertas puede, sin preguntar, pausar los permisos del agente y cerrar sesiones. Para lo demás, llama a Delia, la directora.

| Qué pasa | ¿Sigue? | ¿En la lista? | ¿Se deshace? | Qué hacés primero |
| --- | --- | --- | --- | --- |
| El agente está mandando a cada visitante los datos de otro, uno por minuto | Sí | Sí: pausar | Sí: reanudar | Pausar; después, llamar a Delia |
| Ayer el agente mandó tres correos con datos ajenos. Terminó su tarea y desde entonces está apagado | No | Sí: pausar | Sí: reanudar | Llamar a Delia |
| Un equipo del planetario está copiando archivos hacia afuera, y la única forma de frenarlo es desconectar el servidor | Sí | … | … | … |

Completá la última fila en tu hoja, con la razón en una frase. La respuesta está al final de la solución de la práctica.

## Qué se dice al llamar

Quien atiende el teléfono necesita cuatro cosas, en este orden:

1. **Qué se ve,** con la hora: «desde las 10:05 el agente manda datos de una persona a otra; van once».
2. **Qué hice:** «lo pausé a las 10:16».
3. **Qué no sé:** «si alguien ya abrió esos correos».
4. **Qué necesito, y para cuándo:** «que decidas hoy si avisamos a esas once personas».

Las primeras tres son hechos. La cuarta dice si llamás por ayuda o por autoridad.

**Si el caso toca a quien habría que llamar,** se llama a otra persona. Si la cuenta que hizo algo raro es la de Hugo, no alcanza con escribirle a Hugo: quien usa su cuenta podría leer el mensaje. No quiere decir que haya hecho algo malo. Los criterios tienen que decir a quién se llama en ese caso.

> **Fuente:** explicación, tabla y casos propios. Que conviene tener más de una persona de contacto por sistema y caminos claros para escalar, de [Incidents (Incident Management)](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español.
