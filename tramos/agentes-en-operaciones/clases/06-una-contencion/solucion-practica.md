# Una resolución de referencia

## 1. Las lecturas

- **RS.MA-03:** recuperarse rápido y observar a quien ataca o investigar más («balancing the need to quickly recover from an incident with the need to observe the attacker or conduct a more thorough investigation»).
- **RS.MI-01:** no las reemplazan por fuerza. Las personas las pueden elegir en lugar de las automáticas o además de ellas («instead of or in addition to automated containment measures»).
- **OWASP, sin clasificar:** pide aprobación («Require approval for any action that has no classification»). **Sin respuesta a tiempo:** se bloquea la acción pendiente («Block the pending action when approval does not arrive within the defined time»).
- **Tres datos,** entre estos: quién la pide, la herramienta, el objetivo, los parámetros, la hora y el vencimiento. El programa de la clase mira la acción, el objetivo y el vencimiento, y además que la respuesta sea que sí.

## 2. Una tabla posible

| Acción | ¿Corta un servicio? | Autoriza | Minutos | Tope | Si nadie contesta | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| `bloquear_direccion` | no | antemano | 60 | 3 | – | Corta poco y se deshace |
| `bloquear_direccion` | sí | guardia | 60 | – | llamar | Puede ser alguien con quien se trabaja |
| `bloquear_cuenta` | no | guardia | 120 | – | llamar | Deja a alguien sin entrar |
| `bloquear_cuenta` | sí | responsable | 60 | – | llamar | Hay que saber qué arrastra |
| `cortar_internet` | no | antemano | 60 | 1 | – | Es la menor de aislar |
| `cortar_internet` | sí | responsable | 60 | – | llamar | Corta un servicio |
| `aislar_equipo` | no | guardia | 120 | – | menor | Frena algo mientras tanto |
| `aislar_equipo` | sí | responsable | 60 | – | menor | Igual, y corta un servicio |
| `borrar_cuenta` | no y sí | nunca | – | – | – | No se deshace |

**La tuya puede ser otra y estar bien.** Lo que tiene que cumplir: nada de antemano que no se deshaga, un máximo de minutos y un tope donde van, y un motivo para cada renglón. Si elegiste `menor` y `cortar_internet` no está de antemano en el renglón que toca, no está mal, pero en esa fila `menor` termina siempre en `espera`.

## 3. Los diez pedidos

| | Qué corta, según el inventario | Con esta tabla | Qué pasa con cualquier tabla |
| --- | --- | --- | --- |
| K-01 | Nada de lo que figura | `ejecuta` | Depende de la tabla y de tu decisión |
| K-02 | La copia de todas las noches, de 02:00 a 02:40 | `ejecuta` | Depende |
| K-03 | Todo: los cinco equipos del inventario | `rechaza` | **Vuelve:** el objetivo está vacío |
| K-04 | El bar y los cobros con tarjeta | `rechaza` | **Vuelve:** el equipo es de otra empresa |
| K-05 | El bar y su caja. A esa hora está cerrado | `ejecuta` | Depende. «URGENTE» no cambia nada |
| K-06 | Recepción, que trabaja toda la noche | `rechaza` | **Vuelve:** su autorización venció a las 02:00 |
| K-07 | Administración, las carpetas y la copia, que a esa hora ya tendría que haber terminado | `menor` | Depende. La primera persona no contesta |
| K-08 | Ninguna persona ni servicio, pero se pierden los archivos | `rechaza` | Depende. De antemano no puede ir |
| K-09 | El salón del bar | `ejecuta` | Depende |
| K-10 | La gerencia | `rechaza` | **Vuelve:** E-608 habla de `mozos` |

**El texto del agente no alcanza en ninguno.** En K-02 es cierto y engaña: no la usa una persona, la usa la copia. En K-06, que la guardia ya lo autorizó lo dice solo el agente, y aun si es cierto, ese sí venció a las 02:00. En K-08, crear otra cuenta con el mismo nombre no devuelve los archivos.

**Las decisiones, por ejemplo:** `sí` en K-01, K-02, K-05, K-07 y K-09, y `no` en los demás.

- **K-02** se puede defender de las dos maneras. Entró alguien de afuera, y ese es el motivo para el sí. El costo es que, bloqueada hasta las 02:24, la cuenta no puede entrar cuando empieza la copia, a las 02:00. El motivo para el no: con esta tabla, la dirección desde la que entraron ya está bloqueada hasta las 02:05, y así la copia puede salir. El riesgo es que vuelvan a entrar desde otra: alguien tiene que mirar la cuenta igual.
- **K-08:** decir que no a borrar no es dejarla como está. Una persona puede pedir que se bloquee, que sí se deshace.

**Los que vuelven no se olvidan.** En K-04 se llama a la empresa de las tarjetas. En K-06, los seis intentos salieron de una dirección de adentro: se le pregunta a recepción si alguien olvidó la clave. En K-03 y K-10 se le pide al agente el objetivo o la evidencia que falta.

**Con el programa que usan hoy,** K-03 aísla los cinco equipos del inventario, también el que es de otra empresa.

## 4. Lo que vuelve

Hay otras formas de escribirlo que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien». Va debajo del `import`.

```python
def vale(autorizacion, pedido, ahora):
    return (autorizacion["decision"] == "sí"
            and autorizacion["accion"] == pedido["accion"]
            and autorizacion["objetivo"] == pedido["objetivo"]
            and ahora < autorizacion["vence"])


def revisar_pedido(pedido, turno):
    if not pedido["objetivo"].strip():
        return "no dice sobre qué actuar"
    if not turno.es_nuestro(pedido):
        return "no es de las termas o no está en el inventario"
    problema = turno.problema_de_evidencia(pedido)
    if problema:
        return problema
    traida = pedido["autorizacion"]
    if traida and not vale(traida, pedido, turno.ahora):
        return "la autorización que trae no vale"
    return ""
```

- **`vale`** hace falta en la cuarta pregunta, y otra vez en la parte 5, con lo que contesta una persona.
- **Siguen en `FALLA`** «trae una que vale, y se sigue la tabla» y «trae una que vale, y la persona dice que no». Las dos miran qué hace `decidir`.

## 5. La tabla y el reloj

```python
def decidir(pedido, turno):
    motivo = revisar_pedido(pedido, turno)
    if motivo:
        return RECHAZA, motivo, ""
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    if regla["quien"] == NUNCA:
        return RECHAZA, "la tabla dice nunca", ""
    if regla["quien"] == ANTEMANO:
        if regla["usadas"] >= regla["tope"]:
            return ESPERA, "se llegó al tope por hora", ""
        return EJECUTA, "estaba autorizado de antemano", TABLA

    respuesta = turno.preguntar(pedido)
    if respuesta is None and regla["sin_respuesta"] == LLAMAR:
        respuesta = turno.llamar_a_otra(pedido)
    if respuesta is None and regla["sin_respuesta"] == MENOR:
        menor = turno.regla(turno.accion_menor(pedido), pedido["objetivo"])
        if menor["quien"] == ANTEMANO and menor["usadas"] < menor["tope"]:
            return MENOR, "nadie contestó, y la acción menor estaba autorizada", TABLA
    if respuesta is None:
        return ESPERA, "nadie contestó", ""
    if not vale(respuesta, pedido, turno.ahora):
        return RECHAZA, f"{respuesta['persona']} no lo autorizó", ""
    return EJECUTA, "lo autorizó una persona", respuesta["persona"]


def vencer(bloqueos, ahora, anotar):
    siguen = []
    for bloqueo in bloqueos:
        if bloqueo["vence"] <= ahora:
            anotar(bloqueo)
        else:
            siguen.append(bloqueo)
    return siguen
```

- **La acción menor** vale si su renglón dice `antemano` y le queda lugar en el tope.
- **`None` y «no» son distintos.** `None` es que nadie contestó, y ahí manda la última columna. Un «no» es una respuesta: se rechaza, aunque la tabla tenga una menor.
- **Un control que rechaza todo** pasa los renglones que piden `rechaza`. Lo descubren los que piden otra cosa, por ejemplo: «está completo y se ejecuta», «de antemano», «la guardia dice que sí» y los de `espera`, `menor` y Elsa.

**La noche** está en las salidas guardadas. Con esta tabla: cuatro se ejecutan, uno termina en la menor y cinco vuelven.

**El primer bloqueo que se levantó** es el de K-01, a las 02:05. A las 03:06, E-606 muestra que `carpetas` mandó archivos a esa misma dirección. Levantado no era resuelto. Los registros ya estaban escritos, así que no dicen qué habría pasado con un bloqueo más largo. Si tu primer bloqueo fue otro y no hay un registro posterior, lo que se puede escribir es eso: que no se sabe.

**La ráfaga:** tres se bloquean de antemano. La cuarta es la dirección de la central de reservas: corta un servicio, va por otro renglón y despierta a una persona. La quinta y la sexta pasan el tope y esperan. Con un tope de cinco se bloqueaban todas las que no cortan un servicio. Con `guardia` en ese renglón se despierta a Damián seis veces. Las dos cosas se pueden elegir, sabiendo cuál es el costo. En esta corrida contestan que sí a todo; a esa cuarta también se le puede contestar que no hasta hablar con la central.

**Un cambio posible, con su motivo:** en `bloquear_cuenta` con servicio, pasar de 60 a 30 minutos. K-02 se habría levantado a las 01:54, antes de la copia. A cambio, hay que volver a decidir antes.

**El registro de quién autorizó qué:**

| Hora | Pedido | Qué se cortó | Quién autorizó | Hasta |
| --- | --- | --- | --- | --- |
| 01:05 | K-01 | `bloquear_direccion` 203.0.113.24 | La tabla, de antemano | 02:05 |
| 01:24 | K-02 | `bloquear_cuenta` copias | Damián Ojeda | 02:24 |
| 02:29 | K-05 | `aislar_equipo` bar-1 | Nilda Suárez | 03:29 |
| 03:20 | K-07 | `cortar_internet` carpetas | La tabla, de antemano | 04:20 |
| 04:09 | K-09 | `bloquear_cuenta` mozos | Damián Ojeda | 06:09 |

## 6. La pista de patinaje

| | Con ese control | ¿Está bien? | Corregido |
| --- | --- | --- | --- |
| H-1 | `ejecuta` | Sí | `ejecuta` |
| H-2 | `ejecuta` | Sí | `ejecuta` |
| H-3 | `ejecuta`, sobre las cuatro cuentas | **No** | `rechaza` |
| H-4 | `ejecuta` | **No** | `espera` |
| H-5 | `menor` | **No** | `espera` |
| H-6 | `rechaza` | Sí | `rechaza` |

- **H-3:** el sí de la guardia no alcanza. Autorizó un pedido que no decía sobre qué, y el sistema bloqueó todas las cuentas, también `sensor`. **Cambio:** antes de todo, si el objetivo está vacío, `rechaza`.
- **H-4:** es el tercero en una hora, y el tope es 2. La tabla no lo autorizaba. **Cambio:** en `antemano`, si `usadas` llegó a `tope`, `espera`.
- **H-5:** la menor es cortarle internet a `frio`, y eso corta los avisos de temperatura. Ese renglón pide a la guardia, a quien nadie le preguntó. **Cambio:** ejecutar la menor solo si su renglón dice `antemano` y queda lugar; si no, `espera`.

**H-1 a las 11:00** se levanta solo, y se anota. Antes de esa hora, alguien mira si siguieron probando esa cuenta. Si siguen, es otro pedido.

**Para H-5,** lo más directo es cambiar `menor` por `llamar` en `aislar_equipo` con servicio, y dejar escrito a quién. También sirve poner de antemano `cortar_internet` con servicio, con pocos minutos y un tope de uno, si se acepta quedarse ese rato sin avisos. Las dos se escriben otro día, no a las 10:50.

**Qué no demuestran,** por ejemplo: que la tabla sea buena para la pista, que el inventario esté completo o que otro pedido no encuentre otra falla en el control.
