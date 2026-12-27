# Frenar al agente no es frenar sus acciones

## Entre el pedido y la acción hay un camino

Un **agente** es un programa donde un modelo de lenguaje elige los pasos. El modelo pide una acción y otro programa la ejecuta. Entre las dos cosas puede haber espera.

Caso ficticio. En una fábrica de velas, un agente mira los ingresos y pide bloquear cuentas:

```text
agente  ->  cola de pedidos  ->  programa que ejecuta  ->  cuenta bloqueada
```

La **cola** guarda los pedidos en orden. El programa que ejecuta saca uno, mira si está permitido y lo hace. El agente ya no interviene.

Entonces «paralo» puede querer decir cosas distintas, según en qué punto del camino cortes.

## Cuatro cortes

| Corte | Qué frena | Qué puede seguir |
| --- | --- | --- |
| **Pedirle que pare** | Lo que el agente decida no hacer | Todo, si no hace caso |
| **Terminar su proceso** | Los pedidos nuevos | Los que ya estaban en la cola |
| **Retirarle el permiso** | Lo que hace por su cuenta | Lo que ya tenía una autorización firmada, si el programa la acepta sola |
| **Frenar la cola** | Los pedidos que pasan por ella | Los que van por otro camino, como una vía urgente |

Un **proceso** es un programa que está corriendo. Un **permiso** vale hasta que alguien lo retira; acá, una **autorización** es la firma de una persona para una sola acción.

La tabla describe este caso. En otro sistema, el programa puede volver a mirar el permiso antes de cada acción, o puede no haber vía urgente. Se averigua antes, un día tranquilo.

El centro de ciberseguridad del Reino Unido, el NCSC, dice lo mismo sobre el corte de emergencia: puede hacer falta más que parar los procesos, y los controles tienen que cubrir el sistema más amplio. La lista de OWASP para aplicaciones con agentes nombra juntos el corte rápido y la anulación de credenciales.

## Un caso resuelto

En la fábrica son las 16:00. El agente ya bloqueó la cuenta `depósito` hasta las 18:00. Tiene un pedido en la cola, sobre la cuenta `ventas`. Vera termina el proceso.

1. **¿Pide algo más?** No. Ya no corre.
2. **¿Y `ventas`?** Se bloquea a las 16:01. El pedido estaba en la cola, y el programa que la atiende sigue andando.
3. **¿Y `depósito`?** Sigue bloqueada hasta las 18:00. Terminar el proceso no deshace lo que ya se hizo.
4. **¿Qué tendría que haber hecho?** Terminar el proceso **y** frenar la cola. Después, decidir qué pasa con los dos.

Ninguno de los cuatro cortes levanta un bloqueo. Frenar es impedir lo próximo. De lo anterior se ocupa alguien.

Antes del chequeo, tapá la tabla y decí qué puede seguir después de cada corte.

> **Fuentes:** que frenar puede pedir más que parar los procesos, adaptado de «Emergency shutdown» en [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), del National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). El corte rápido junto con la anulación de credenciales, adaptado de la medida 4 de ASI10 en [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. Los cuatro cortes, la tabla y el caso son propios.
