# Un plazo fijo o caso por caso

¿Cuánto se espera? Hay dos respuestas serias, y no coinciden.

## La misma fecha para todos

Project Zero, un equipo de Google que busca fallas, publica su regla: **90 días** después del aviso cuenta los detalles, haya arreglo o no. Si encuentra pruebas de que alguien ya usa la falla contra personas reales, son **7 días**. Admite excepciones y dice que en 12 años dio cinco.

Esos números envejecen. La página, leída el 23 de diciembre de 2026, anuncia 60 días desde el 2 de febrero de 2027 y 30 desde el 3 de enero de 2028. Abrila el día que la uses.

## Depende

La guía de CERT/CC contesta que no hay un número correcto y propone mirar los hechos:

- **Para adelantar:** alguien ya la usa; el fabricante no responde o no actúa de buena fe; todos los afectados ya se actualizaron.
- **Para esperar:** el fabricante todavía no terminó, pero avanza; el daño posible es muy grave; apareció algo nuevo que cambia el problema.

También dice que toda fecha acordada es provisoria: quien ataca no firmó el acuerdo.

| | Plazo fijo | Caso por caso |
|---|---|---|
| **A quién protege mejor** | A quienes usarían un programa cuyo fabricante demora sin fin | A quienes quedarían expuestos si se publica antes de poder arreglar |
| **Qué arriesga** | Publicar los pasos cuando falta poco para el arreglo | Que «un poco más» se repita y nadie se entere |
| **Qué exige** | Decir la regla desde el primer aviso | Escribir qué hechos cambiarían la decisión |

## Una regla que dice otra cosa

La política de INCIBE-CERT pone «compartir la vulnerabilidad con terceros» entre las acciones no permitidas. No es un secreto para siempre: ese organismo coordina con el fabricante y hace él la publicación. **Es la regla de ese organismo.** OWASP y CERT/CC admiten, en ciertas condiciones, que publique quien encontró la falla. Antes de avisar por un canal, leé qué pide.

## Las preguntas de esta clase

Para decidir caso por caso, contestá en orden:

1. **¿Alguien ya la usa?** Entonces quienes están en riesgo necesitan saber hoy qué hacer, aunque no haya arreglo.
2. **¿Ya hay arreglo?** Entonces tienen que enterarse de que hay que instalarlo. Los pasos pueden esperar a que muchos lo hagan.
3. **¿Quien arregla contesta y avanza?** Si es así, esperá hasta una fecha. Si no, insistí por otra vía. Si ya insististe, pedí ayuda a un coordinador. Si la fecha pasó y nada se mueve, publicar es una opción.

Es una ayuda para ordenar los hechos. Podés apartarte si decís qué hecho te lleva a otra respuesta.

## Si el sistema no es tuyo

Todo lo anterior habla de una falla vista **en una copia propia**. Una autorización dice quién permite probar, qué sistema y hasta dónde; sin ella, sobre un sistema ajeno no se prueba nada.

A veces la falla aparece sola: abrís tu factura y ves la de otra persona. Entonces **frenás**, no copiás esos datos ni probás si pasa de nuevo, anotás la hora, la página y qué habías tocado, y **avisás** a quien maneja ese sistema.

## Para llevarte

- Un aviso útil deja repetir la falla en una copia propia y dice qué no se probó.
- Una advertencia vale si quien la lee puede hacer algo hoy.
- El plazo fijo y el caso por caso protegen a personas distintas. Decí a quién deja expuesto tu elección.
- En un sistema ajeno: frenar, no copiar y avisar.

> **Fuentes, en inglés y solo enlace:** [Vulnerability Disclosure Policy](https://projectzero.google/vulnerability-disclosure-policy.html) de Project Zero; [Disclosure Timing](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/disclosure_timing/), [Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/) y [Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/) de CERT/CC. En español, solo enlace: [Política de reporte de vulnerabilidades](https://www.incibe.es/incibe-cert/sobre-incibe-cert/politica-reporte-vulnerabilidades) de INCIBE-CERT. La tabla y las tres preguntas en orden son de esta clase. No es asesoramiento legal: qué se puede probar y publicar depende también de la ley y de los contratos de cada lugar.
