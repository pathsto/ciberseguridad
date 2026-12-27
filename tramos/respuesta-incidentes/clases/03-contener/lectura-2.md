# La que alcanza, y no la más grande (8 min)

Con el daño a la vista dan ganas de desenchufar todo, o de no tocar nada hasta entender. Las dos cosas pueden ser un error.

## Primero, dos preguntas

1. **¿El daño sigue ahora?**
2. **Lo que falta dañarse, ¿se podría reparar?**

| | Se puede reparar | No se puede reparar |
| --- | --- | --- |
| **Sigue** | Juntá lo que la medida se va a llevar, y después frená | **Frená primero.** Lo que se pierde, se anota |
| **Ya terminó** | Juntá con calma. Si vas a cortar algo, decí qué ganás | Lo mismo |

Un archivo que salió a internet no vuelve. Un horario cambiado en un borrador, sí. Por eso, **esperar para juntar evidencia no vale cuando el daño sigue y no se puede reparar**: cada minuto de evidencia lo paga otra persona.

Hay tareas que llevan segundos, como sacar la lista de conexiones. Si alguien la saca mientras otra persona corta, mejor. Lo que no vale es que el corte la espere.

## Después, por dónde pasa el daño

Una medida frena solo si corta **el camino** por el que pasa el daño:

- **los pasos de un agente:** pausarlo;
- **una cuenta que alguien usa:** suspenderla;
- **una conexión del equipo hacia internet:** cortar la salida;
- **la red, en cualquier dirección:** aislar;
- **el propio equipo:** un programa que trabaja con archivos de ese disco no necesita la red.

Si el daño sigue después de la medida, el camino era otro. No quiere decir que haya que hacer más de lo mismo.

## Y entre las que alcanzan, la que cuesta menos

El NIST pide pensar antes qué le hace cada medida al trabajo. Su ejemplo es sacar de servicio un sistema crítico durante horas para copiar su disco. CISA, la agencia de ciberseguridad de Estados Unidos, nombra tres cosas para comparar: qué servicios se caen, cuánto dura y cuánto frena la medida, y qué le hace a la evidencia.

Si dos medidas frenan lo mismo, elegí la que deja a menos gente sin trabajar y se lleva menos rastros.

## Dos guías que no coinciden

El RFC 3227 pide no apagar hasta terminar de juntar evidencia. La guía de PagerDuty, una empresa que atiende avisos de fallas, dice que hay que frenar el ataque lo antes posible, por el medio que sea, y nombra apagar los servidores.

Miran cosas distintas. El RFC trata de cómo juntar evidencia; PagerDuty, de un ataque en curso. La tabla de arriba dice cuándo pesa cada una.

El RFC agrega un aviso: desconectar un equipo puede disparar un programa que borre rastros al notar que se quedó sin red. Cortar sigue siendo lo correcto si el daño no se repara, pero después hay que mirar qué pasa adentro.

## Para completar

**Caso ficticio.** En una imprenta pasan tres cosas:

| Qué pasa | Medida | Por qué esa |
| --- | --- | --- |
| Un agente publica un precio equivocado por minuto | Pausarlo | El daño son sus pasos |
| Alguien entra con la cuenta de la encargada y borra pedidos sin copia | Suspender esa cuenta | El daño entra por ahí, y los pedidos no vuelven |
| La computadora de la caja copia ventas a otra computadora del mismo local. Alguien propone cortarle la salida a internet | Aislarla | … |

Completá el último motivo en tu hoja, en una frase. La respuesta está al final de la solución de la práctica.

> **Fuente:** el efecto de cada medida sobre el trabajo y el ejemplo del sistema crítico, del §3.1.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Frenar lo antes posible, de [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español. **Solo enlace:** lo que CISA compara, de «Containment», página 14 de sus [Playbooks](https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf); no apagar antes de terminar y el aviso sobre desconectar, del §2.2 del [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), de Brezinski y Killalea. Las dos preguntas, los caminos y la imprenta son propios.
