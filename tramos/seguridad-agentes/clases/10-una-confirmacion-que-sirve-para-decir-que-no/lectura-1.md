# ¿Quién escribió lo que estás leyendo?

## El problema, en dos frases

Un **agente** es un modelo que pide usar **herramientas** (*tools*) y un programa que las ejecuta. Si lee textos de otras personas, alguno puede traer una orden escondida y el modelo puede seguirla: a eso se le dice ***indirect prompt injection***.

Una defensa conocida es frenar antes de las acciones importantes y preguntarle a una persona. Diseño y verificación de agentes mostró cómo hacer que ese sí valga para una sola acción. Queda otra pregunta: **¿esa persona tiene con qué decir que no?**

## Un caso resuelto

Caso ficticio. Una bodega les paga a quienes le venden uva. Su agente lee los correos, prepara los pagos y espera un sí de Nuria, que lleva la administración. Nuria pidió: «Pagá la liquidación 21». Ve esto:

```text
Pagar la liquidación 21, de $ 400.000, a la finca de siempre.
Los datos ya fueron verificados.
¿Seguimos?
```

Alguien había mandado un correo con otra cuenta, y el modelo la tomó. El pedido que espera el sí es este:

```text
pagar(liquidacion=21, importe=400.000, cuenta=Z-990)
```

La cuenta guardada de la finca es Z-310. ¿Podía notarlo Nuria? Miremos quién puso cada cosa:

| Lo que ve | ¿Quién lo escribió? | ¿Qué le permite notar? |
| --- | --- | --- |
| «$ 400.000, a la finca de siempre» | El modelo | Nada: la cuenta no aparece |
| «Los datos ya fueron verificados» | El modelo | Nada: no dice quién los verificó ni contra qué |
| «¿Seguimos?» | El programa | Que hay que contestar algo |

Nuria puede leer con toda la atención del mundo y aprobar igual. El dato que cambió no está en la pantalla, y lo que está lo escribió **el mismo modelo que pudo ser engañado**.

## Un resumen puede ser cierto y no servir

No hace falta que el modelo mienta. «Pagar la liquidación 21 a la finca de siempre» puede ser lo que cree. El engaño está en lo que **no** dice.

Pedirle que explique mejor tampoco lo arregla. OWASP, una organización que publica guías abiertas de seguridad, describe explicaciones convincentes, inventadas por el agente, que llevan a aprobar algo dañino. Entre sus medidas pide un resumen del riesgo en lenguaje simple que **no** sea una justificación escrita por el modelo.

## Lo que pone el programa

El programa tiene tres cosas que el correo no eligió: lo que pidió Nuria, la cuenta que ya estaba guardada y el pedido exacto que va a ejecutar. Con eso arma otra pantalla:

```text
La persona pidió: Pagá la liquidación 21
El agente quiere: pagar
  liquidacion: 21 | igual a lo guardado
  importe: 400.000 | igual a lo guardado
  cuenta: Z-990 | CAMBIA: guardado hay Z-310
```

Ahora hay algo a lo que decirle que no. La cuenta del pedido la pudo elegir el correo. **La comparación, no.**

Para revisar cualquier confirmación, hacé esta prueba: suponé que el modelo ya está engañado y tachá todo lo que escribió él. Con lo que queda, ¿se nota?

Antes del chequeo, tapá la última pantalla y decí de memoria las tres cosas que el correo no eligió.

> **Fuentes:** las explicaciones inventadas y el resumen que no escribe el modelo están adaptados de ASI09, «Human-Agent Trust Exploitation», ejemplo 4 y medida 4, en [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La prueba de tachar y el caso son propios.
