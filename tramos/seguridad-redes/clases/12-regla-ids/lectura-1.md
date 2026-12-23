# De una pregunta a una regla (8 min)

Un **sistema de detección de intrusiones** (*intrusion detection system*, IDS) compara el tráfico que ve con una lista de patrones y avisa cuando algo coincide. Cada patrón es una **regla** (*rule* o *signature*). El programa no sabe qué es peligroso: sabe qué le pidieron buscar.

Lee una copia del tráfico en algún punto de la red. Ese punto se llama **sensor**, y solo ve lo que pasa por ahí. En esta clase usamos **Suricata**, un IDS libre, y le damos archivos guardados en lugar de una red.

## Primero, la pregunta

**Caso ficticio.** Una pista de patinaje anota sus turnos en el servidor `turnos` (`10.13.2.8`). Los equipos del mostrador están en `10.13.1.0/24`. Un turno se cancela, pero no se borra: borrarlo pierde el historial. El programa igual acepta borrar.

«Avisame si pasa algo raro con los turnos» no se puede convertir en una regla. Esto sí:

> ¿Algún equipo del mostrador le pide a `turnos`, por HTTP sin cifrar, que borre algo?

En HTTP, eso es un pedido con el método `DELETE`. La pregunta ya dice quién, a quién, con qué protocolo y qué hay que encontrar.

## La regla, por partes

```text
alert http 10.13.1.0/24 any -> 10.13.2.8 any (msg:"Alguien borra un turno"; flow:established,to_server; http.method; content:"DELETE"; sid:1000021; rev:1;)
```

| Parte | Qué dice |
| --- | --- |
| `alert` | La **acción**: qué hacer si coincide. Acá, avisar. |
| `http` | El protocolo. Suricata lo reconoce por lo que viaja, no por el número de puerto. |
| `10.13.1.0/24 any` | De dónde sale: esa red, desde cualquier puerto. |
| `->` | El **sentido**: de lo que está a la izquierda hacia lo que está a la derecha. |
| `10.13.2.8 any` | A dónde va: ese servidor, a cualquier puerto. |
| `( … )` | Las **opciones**, cada una terminada en punto y coma, también la última. |

Las opciones de esta regla:

- `msg` es el texto del aviso. Lo va a leer alguien apurado: que diga qué pasó.
- `flow:established,to_server` pone dos condiciones. `established`: la conexión TCP completó su apertura, con sus tres pasos (`SYN`, `SYN+ACK`, `ACK`). `to_server`: el paquete va del cliente al servidor.
- `http.method; content:"DELETE";` se leen juntas. La primera elige **dónde** mirar, el método del pedido. La segunda dice **qué** texto buscar ahí.
- `sid` es el número que identifica la regla. Para las propias se usa el rango de 1000000 a 1999999. `rev` es su versión, y sube cuando la cambiás.

El orden importa: `http.method` va **antes** del `content` al que se aplica.

> **Solo consulta:** [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html) y [Flow Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/flow-keywords.html), §8.10.2, documentación de Suricata 7.0.10, en inglés. Paráfrasis; el caso y la regla son propios. El rango para reglas propias está en [sidallocation.org](https://sidallocation.org/).

## Qué hace con seis pedidos

Pasamos la regla por seis capturas armadas para este caso. Esto dio Suricata 7.0.10:

| Qué hay en la captura | ¿Avisa? | Por qué |
| --- | --- | --- |
| `DELETE /turnos/31`, al puerto 80 | Sí | Es la pregunta |
| `DELETE /turnos/99`, al 8080; contesta 404 | Sí | Vale cualquier puerto, y la regla mira el pedido |
| `GET /turnos/31` | No | El método es otro |
| `GET /DELETE` | No | La palabra está en la ruta, no en el método |
| `GET /ayuda`, y la respuesta dice «DELETE borra un turno» | No | La palabra viaja hacia el cliente, y en el cuerpo |
| `DELETE /turnos/31`, pero a `10.13.2.9` | No | Es otro servidor |

Un aviso dice que **un paquete coincidió con la regla**. No dice que haya un ataque, ni quién estaba sentado en ese equipo.
