# Qué comprueba el programa

## Una regla por tipo

El **verificador** es un programa corto que recibe una afirmación y le pone uno de tres estados:

| Tipo | Qué mira | Si se cumple todo | Si no |
| --- | --- | --- | --- |
| **hecho** | Lo citado existe, tiene ese campo y dice ese valor | comprobada | rechazada |
| **ausencia** | La consulta, repetida ahora, da cero. Y la fuente estaba completa en **cada** equipo y en **todo** el período | comprobada | rechazada |
| **deduccion** | No la decide | para revisar | para revisar |

El verificador no le pregunta nada al agente. Va a los datos guardados y mira él.

## Cero filas no alcanza

Una búsqueda vacía puede querer decir dos cosas: que no hay eventos, o que faltan datos. Se ven igual. Para separarlas hace falta saber cuándo la **fuente**, el lugar de donde salen los registros, estaba completa. Un **hueco** es un rato del que no llegó nada.

La guía de OWASP sobre evidencia de agentes lo pregunta así: si faltara un evento, ¿se notaría? Pide fijar el período y compararlo con una lista de lo esperado que no pueda cambiar quien entrega el informe.

En la práctica, esa lista es una tabla de **tramos completos**: para cada fuente y equipo, de qué hora a qué hora llegó todo. La arma el programa que junta los registros, no el agente.

## Rechazada no quiere decir falsa

El motivo importa tanto como el estado:

- **«El registro dice otra cosa»**: mirá qué dice. Si trae el dato contrario, como otro responsable, contradice lo que se afirmó. Si dice «sin dato», contradice que la herramienta lo haya dicho; de lo demás no se sabe.
- **«La cita no existe»**: no hay nada que la sostenga. Lo que afirma podría haber pasado igual.
- **«Hay un hueco»**: no se sabe.

Sin un dato contrario, no se puede escribir lo contrario. Rechazar es decir «con esto, no», y volver a buscar.

## El texto lo arma el programa

Mirá esta afirmación, del caso ficticio de las velas:

```text
texto:     La cuenta depósito entró bien a las 21:50.
tipo:      hecho
evidencia: cita V-29, campo resultado, valor fallido
```

V-29 existe y dice `fallido`. La evidencia es cierta, y el texto dice lo contrario. Un programa corto compara campos con valores; no entiende una frase. Si mostrara el texto del agente con el sello «comprobada», estaría avalando algo falso.

Por eso, cuando la evidencia pasa, el programa escribe **su propio texto** con los datos citados:

```text
V-29 (jueves 21:50, ingresos, oficina, depósito): resultado = fallido
```

Lo que el agente agregue se muestra aparte, sin comprobar, y lo lee una persona. «Comprobada» habla de la evidencia, nunca de la frase.

## Uno para completar

En la fábrica, el agente afirma que la cuenta `ventas` no entró a `oficina` ni a `taller` entre las 20:00 y las 23:00. La consulta da cero. Tramos completos de la fuente `ingresos`:

| Equipo | Tramos completos del jueves |
| --- | --- |
| `oficina` | 00:00 a 24:00 |
| `taller` | 00:00 a 21:15 y 21:40 a 24:00 |

Completá en tus notas: «En `oficina` se cumple porque…. En `taller` no se cumple porque…. El estado es…, y lo que se puede decir de `taller` es…».

> **Fuente:** fijar el período y comparar con una lista de lo esperado que no controle quien entrega el informe, adaptado de la pregunta 4 de [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y aplicación a una búsqueda en registros. La tabla, los estados y el caso son propios.
