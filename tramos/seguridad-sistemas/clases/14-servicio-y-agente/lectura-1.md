# Quién lo pidió y quién lo hizo

## Tres formas de trabajar

Caso ficticio. Vivero Quintral lleva los turnos de riego en unas planillas. Hay tres que las usan:

- **Irupé**, la encargada, las lee y las corrige.
- **`turnos`**, un **servicio**: un programa que corre de fondo y muestra la planilla en una página. Sus pasos están escritos en el código y son siempre los mismos.
- **`agente-riego`**, un **agente**: recibe un pedido en palabras, como «armá el borrador de la semana 52», y va eligiendo los pasos. Casi siempre los elige con un modelo de lenguaje.

La diferencia importa para los permisos. De `turnos` se puede leer el código y saber qué archivos va a tocar. Del agente no se sabe de antemano: puede equivocarse, o seguir una instrucción que venía escrita en un archivo que leyó. Lo que lo frena no es lo que se espera de él, sino lo que su permiso deja.

## Cada uno con su identidad

Un servicio necesita mostrar quién es, igual que una persona. Para eso tiene su propia cuenta y su propia **credencial**: un secreto o una clave que se le entrega solo a él. Con ella pide lo que necesita **a su nombre**: `turnos` lee la planilla porque leerla es su trabajo, no porque alguien se lo pidió.

El agente también necesita identidad propia. Pero su caso es otro: trabaja **a nombre de alguien**. Hay dos nombres en juego, y los dos hacen falta.

## Hacerse pasar o representar

Irupé quiere que el agente arme el borrador. Hay dos maneras:

| | Con la cuenta de Irupé | Con un permiso prestado |
| --- | --- | --- |
| Cómo entra el agente | Con la contraseña o la sesión de ella | Con su propia credencial, y un permiso que ella le presta |
| Quién es, para el sistema | Irupé | `agente-riego`, a nombre de Irupé |
| Qué puede hacer | Todo lo que puede ella | Solo lo que el permiso dice |
| Cómo se lo frena | Cortando la cuenta de Irupé | Retirando ese permiso |

En inglés, lo primero se llama *impersonation*, hacerse pasar por alguien. Lo segundo, *delegation*: el agente sigue siendo él, e Irupé le prestó una parte de lo que puede.

## Un caso resuelto

El 18 de diciembre desaparece la planilla de la semana 50. El registro dice:

```text
10:06  pidió irupe   hizo irupe   borrar  planillas/semana-50.csv
```

1. **¿Qué muestra?** Que a las 10:06 alguien usó la cuenta de Irupé para borrar.
2. **¿Fue ella?** Si el agente trabaja con su cuenta, no se puede saber. El renglón sería igual en los dos casos.
3. **¿Se puede averiguar?** Con este registro, no. Habría que buscar otra evidencia, y puede no haber.

Ahora el mismo pedido, con el permiso prestado:

```text
10:06  pidió irupe   hizo agente-riego   borrar  planillas/semana-50.csv   rechazado
```

4. **¿Quién fue?** El agente, con el permiso que le prestó Irupé. Y no pudo: ese permiso no dejaba borrar.

Hay algo que ninguno de los dos renglones dice: si Irupé **quería** que se borrara. «Pidió irupe» quiere decir que el agente usó un permiso de ella. No quiere decir que ella haya ordenado esa acción.

Antes del chequeo, tapá la tabla y decí de memoria en qué se nota, mirando un registro, que un agente trabajó con la cuenta de otra persona.

> **Fuente:** la diferencia entre *impersonation* y *delegation*, del §1.1 del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), que solo se enlaza. Que un agente necesita una identidad distinta de la de las personas y las cuentas de servicio, del principio 01 de [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, dominio público en Estados Unidos. Que un agente puede hacer daño por un error del modelo o por una instrucción metida en lo que lee, de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso y los renglones son propios.
