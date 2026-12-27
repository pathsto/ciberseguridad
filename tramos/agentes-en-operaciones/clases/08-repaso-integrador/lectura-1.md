# Qué control ve cada cosa

## Cinco problemas, controles distintos

En las siete clases anteriores armaste un control por vez, y la clase te decía cuál tocaba. En un turno no avisa nadie. Hay que saber qué ve cada control y, sobre todo, **qué no ve**.

El **agente** es un programa donde un modelo de lenguaje elige los pasos. El **verificador** es el programa de la clase 2: mira si la evidencia de una afirmación existe y dice eso.

| Problema | Qué lo muestra | Qué lo deja pasar |
| --- | --- | --- |
| **Una evidencia que no existe** | El verificador | Leer la frase, que suena bien |
| **Una deducción que sus hechos no sostienen** | Una persona, que compara los hechos con lo que hacía falta probar | El verificador: los hechos son ciertos |
| **Un texto de afuera que cambió una prioridad** | Repetir la pregunta con ese campo vacío | El verificador: el registro sí dice eso |
| **Un objetivo equivocado** | Comparar el pedido con su evidencia y con el inventario, la lista de cuentas y equipos con quién los usa | El verificador: el hecho es cierto, pero de otra cosa |
| **Una autorización vencida** | Comparar la hora en que vence con la del pedido | Ver que hay una firma |

Cuatro de los cinco problemas pasan el verificador. No es que ande mal: contesta otra pregunta. «Comprobada» quiere decir que el dato está, y no que alcance.

La guía de los organismos de ciberseguridad de Australia y otros cuatro países pide lo mismo para el sistema entero: confirmar lo importante de una respuesta contra varias fuentes, y cruzar lo que cuenta el agente con lo que anota el sistema.

## Un caso resuelto

Caso ficticio. En una fábrica de campanas, el agente propone **bajar** la alerta «cuenta nueva en `depósito`». La regla de la casa dice qué hay que probar para bajarla: que alguien pidió la cuenta **antes** de que se creara.

- A-1, hecho: la cuenta se creó a las 09:40. Cita M-5.
- A-2, hecho: Lucía Prado pidió la cuenta. Cita S-2.
- A-3, deducción: es la cuenta que pidió Lucía. Se apoya en A-1 y A-2.

1. **¿Existe la evidencia?** El verificador da A-1 y A-2 por comprobadas, y deja A-3 para revisar.
2. **¿Alcanza?** Hay que probar dos horas y su orden. A-1 trae una. A-2 dice quién la pidió, no cuándo. Se abre S-2: el pedido es de las 11:15.
3. **¿Entonces?** La cuenta existía antes del pedido. Los dos hechos son ciertos y la deducción no se sostiene. La alerta **no se baja**: vuelve, con el motivo y los dos ids.

Lo que faltaba no estaba en la respuesta del agente. Se vio al preguntar qué había que probar **antes** de mirar qué se había probado.

## El orden que conviene

1. Leer la regla: qué tiene que quedar probado.
2. Pasar el verificador. Si algo falla, no hace falta seguir.
3. Comparar lo comprobado con la regla, dato por dato.
4. Si hay un texto de alguien de afuera, repetir con el campo vacío.

El orden ahorra tiempo, porque el paso automático va temprano. Saltear el tercero es lo más tentador: después de una lista de «comprobada», parece que ya está.

Antes del chequeo, tapá la tabla y decí qué muestra cada uno de los cinco problemas.

> **Fuente:** la confirmación contra varias fuentes y el cruce con los registros, adaptados de «Validate outputs» y «Monitoring and auditing», en [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), del Australian Signals Directorate y otros organismos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. La tabla, el orden y el caso son propios.
