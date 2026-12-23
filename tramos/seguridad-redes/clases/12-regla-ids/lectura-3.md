# Avisar o bloquear, y lo que ninguna regla ve (8 min)

Hasta acá la regla avisa. Si cambiás la primera palabra, hace otra cosa:

| Acción | Qué pide |
| --- | --- |
| `alert` | Avisar. El tráfico sigue. |
| `drop` | Descartar el paquete y avisar. |
| `reject` | Mandar un rechazo al que envió el paquete. |

Un sistema que además frena el tráfico se llama **sistema de prevención de intrusiones** (*intrusion prevention system*, IPS). Y para frenar no alcanza con escribir `drop`: el programa tiene que estar **en línea** (*inline*), en el medio del camino, de modo que cada paquete pase por él. Si recibe una copia o lee un archivo, el original ya llegó. `reject` puede intentar cortar una conexión TCP desde afuera del camino, pero muchas veces llega tarde.

> **Solo consulta:** [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html), §8.1.1, y [Eve JSON Format](https://docs.suricata.io/en/suricata-7.0.10/output/eve/eve-json-format.html), §17.1.2.2.1, «Action field», en inglés. Paráfrasis.

## Un campo que se lee mal

Suricata guarda cada aviso en `eve.json`, un archivo con un objeto JSON por renglón. Adentro de `alert` hay un campo `action`, que vale `allowed` o `blocked`.

`allowed` quiere decir que **Suricata no frenó** ese paquete. No dice que alguien haya autorizado el pedido. Una regla `alert` da `allowed`, y una regla `drop` también, si el programa no está en línea.

## Un error cuesta distinto

| | La regla avisa | La regla bloquea |
| --- | --- | --- |
| Falso positivo | Alguien pierde un rato | Alguien no puede trabajar |
| Falso negativo | No te enterás | No te enterás, y quizás creas que está frenado |

Bloquear no arregla una regla imprecisa: la vuelve más cara. Por eso conviene mirar primero qué hubiera bloqueado, durante un tiempo y con el tráfico normal, y recién después decidir. Algunos sistemas traen un modo de simulación para eso.

También cambia **cuándo** se decide. Leyendo una copia, Suricata puede avisar cuando el servidor ya contestó. En línea tiene que resolverlo antes de dejar pasar el pedido.

> **Fuente:** el modo de simulación, el riesgo de bloquear actividad inofensiva y el límite de cortar desde afuera del camino salen de SP 800-94, §4.3.4, de Karen Scarfone y Peter Mell, NIST, dominio público en Estados Unidos. Cambios: síntesis en español y tabla propia.

## Lo que pasó antes de que mirara

`established` pide que Suricata haya visto la apertura de la conexión. ¿Y si el sensor arrancó cuando la conexión ya estaba abierta? Por defecto, Suricata no la retoma. Los paquetes pasan, el texto está ahí, y una regla de HTTP con `established` no avisa.

Se puede cambiar con una opción de la configuración, `midstream`, y tiene su costo: el programa trabaja con conexiones de las que le falta el comienzo. Lo importante es saberlo: **después de reiniciar un sensor hay un rato en el que mira menos de lo que parece**.

> **Solo consulta:** [Suricata.yaml](https://docs.suricata.io/en/suricata-7.0.10/configuration/suricata-yaml.html), §12.1.13.3, «Stream-engine», en inglés. Paráfrasis.

## Para llevarte

- Una regla contesta una pregunta. Si la pregunta no dice quién, a quién y qué, la regla tampoco.
- Probala con lo que tiene que avisar y con lo parecido que no. Cambiá una cosa por vez.
- Que no avise puede querer decir que no pasó, que iba cifrado o que el sensor no lo vio entero.
- Un aviso es una coincidencia. `allowed` dice qué hizo Suricata, no si estaba permitido.
- Para bloquear hay que estar en el camino, y cada falso positivo pasa a cortar trabajo.
