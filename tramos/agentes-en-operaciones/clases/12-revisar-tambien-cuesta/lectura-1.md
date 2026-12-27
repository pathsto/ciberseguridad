# Qué lleva cada alerta con un agente

## Lo que sigue haciendo la persona

Un **agente** es un programa donde un modelo de lenguaje elige los pasos. En esta clase trabaja de noche: lee cada alerta y deja una propuesta escrita. A la mañana, cuando empieza el turno, están todas.

Que las propuestas ya estén hechas no quiere decir que las alertas estén resueltas. Alguien tiene que hacer dos cosas:

- **revisar** cada propuesta: abrir los registros que cita y ver si sostienen lo que dice;
- **rehacer** a mano las que están mal, desde el principio.

La primera se paga en todas. La segunda, solo en algunas, y por eso es la que más se olvida.

## Un caso resuelto

Caso ficticio. En una fábrica de faroles, el turno tiene 300 minutos para alertas y llegan 60 por día. A mano, cada una lleva 10 minutos: entran 300 ÷ 10 = 30 y la mitad queda sin mirar.

Prueban un agente. Revisar cada propuesta lleva 3 minutos, y hay que rehacer una de cada cuatro. ¿Cuánto lleva cada alerta?

- Revisarla: 3 minutos, siempre.
- Rehacerla: 10 minutos, una vez de cada cuatro. Repartido entre las cuatro, 10 ÷ 4 = 2,5 por alerta.
- En total: 3 + 2,5 = **5,5 minutos**.

**Minutos por alerta = revisar + a mano ÷ cada cuántas se rehace una.**

Ahora el turno: 300 ÷ 5,5 = 54,5. Entran **54** enteras, porque media alerta no está atendida. Y para las 60 hacen falta 60 × 5,5 = 330 minutos: faltan 30.

| | Por alerta | Entran | Para las 60 |
| --- | --- | --- | --- |
| **A mano** | 10 | 30 | 600 minutos |
| **Con el agente** | 5,5 | 54 | 330 minutos |

El agente ayuda: de 30 se pasa a 54. Y no alcanza: quedan 6 por día. Las dos frases son ciertas y contestan preguntas distintas. «Cada alerta lleva la mitad» habla de una alerta. «Entran todas» habla de un turno.

## Tres errores fáciles

- **Contar solo la revisión.** 300 ÷ 3 = 100 alertas. Es lo que pasaría si el agente no se equivocara nunca.
- **Sumar los 10 minutos a todas.** 3 + 10 = 13 es lo que lleva **una** de las que se rehacen, no el promedio.
- **Contar como tiempo libre lo que nunca se tuvo.** Las 60 a mano llevaban 600 minutos, y con el agente son 330. Esos 270 de diferencia no le sobran a nadie: el turno tenía 300 y no entraban ni las unas ni las otras.

## Gastar más no asegura revisar menos

Una idea para rehacer menos es pagar más: que el agente dé más vueltas antes de contestar. Un estudio de 2026 comparó cinco formas de trabajar sobre alertas de seguridad y midió cuántos **tokens**, los pedazos de texto por los que se cobra, gastaba cada una. Las que gastaban más no decidían mejor. La que más gastó quedó última o anteúltima en todas las comparaciones. Los autores aclaran que eso no prueba que gastar más **empeore** las decisiones, porque las formas de trabajar cambiaban en más de una cosa.

Lo que queda es una regla modesta: si alguien propone gastar más para rehacer menos, se cuenta de nuevo cuántas se rehacen.

Antes del chequeo, tapá la página y calculá cuánto lleva cada alerta si revisar son 4 minutos, a mano son 9 y se rehace una de cada tres.

> **Fuente:** los resultados sobre tokens, del §5.2 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. El caso y las cuentas son propios.
