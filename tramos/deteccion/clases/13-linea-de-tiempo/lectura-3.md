# Hecho, deducción y hueco (9 min)

Con las horas en orden falta contar el caso. Ahí se cuelan las suposiciones, porque una historia pide que una cosa lleve a la otra. Para que se note qué es cada cosa, cada renglón se parte en tres:

| | Qué va | En el planetario, C1 |
| --- | --- | --- |
| **Hecho** | Lo que dice el registro, y nada más | La cuenta `turno` apagó el proyector desde la consola |
| **Se deduce** | Lo que agregás vos, con el motivo | Alguien estaba en la sala: la consola no acepta conexiones de afuera |
| **Hueco** | Lo que falta y qué lo diría | `turno` la usan cuatro personas, y nadie anota cuándo |

Una prueba rápida para el hecho: si para afirmarlo necesitás **otro** registro o algo que ya sabías del lugar, es una deducción.

Hay palabras que meten una deducción sin avisar. «Después» afirma un orden: revisá si los relojes lo dan. «Entonces», «por eso» y «aprovechó» afirman además un motivo. Que Hugo haya entrado antes del apagón, si se supiera, no diría que lo apagó.

## Hasta dónde llega el caso

La guía del NIST para responder incidentes pide, en RS.AN-03, establecer la secuencia de lo que pasó y **qué equipos y recursos participaron en cada evento**. Para eso hay que poner bordes: el primer rastro, el último y una lista de lo tocado. Con tres palabras:

- **Seguro:** un evento lo muestra dentro del caso. No alcanza con deducirlo.
- **Quizás:** ningún evento lo muestra, y hay un hueco **con nombre** que lo deja abierto: «el registro de esa puerta no llegó».
- **Fuera:** ningún evento lo muestra y ningún hueco conocido lo deja abierto.

«Quizás» sin un hueco al lado es una sospecha suelta. Y dejar algo en «fuera» no lo declara inocente: dice que hoy no hay nada que lo una al caso.

## Cuando llega un registro tarde

Una línea de tiempo se corrige. La guía de respuesta de CISA, la agencia de ciberseguridad de Estados Unidos, pide mantenerla al día con cada hallazgo. Al corregirla, lo que decía antes **no se borra**. Se escribe:

| Qué | Antes | Ahora | Por | Se supo |
| --- | --- | --- | --- | --- |
| El renglón que cambia | Lo que se creía | Lo que se cree | El evento que lo cambió | Cuándo llegó ese evento |

La última columna evita una discusión injusta. Si el lunes alguien decidió algo con lo que había, el miércoles se tiene que poder ver que el dato no estaba. Fijate que son dos horas distintas: cuándo **pasó** y desde cuándo se **supo**.

Un registro atrasado se trata como los demás. Tiene su reloj, su error y su margen. Es fácil olvidarse, justo porque parece la pieza que faltaba.

## Para decidir sin ayuda

**Caso ficticio.** Al día siguiente llega un registro de la puerta lateral del planetario, que había quedado sin conexión:

```text
L1  lateral  marcada 21:01:40  Delia entra
```

El reloj de esa puerta marca de más 30 segundos, con ±5. Hasta ayer, el informe decía: «Delia estaba afuera cuando se apagó el proyector».

Decidí en papel: ¿qué hora corregida le ponés?, ¿se sabe si fue antes de C1?, ¿qué queda de la frase del informe y qué escribís en las cinco columnas? La respuesta está al final de la solución de la práctica.

## Para llevarte

- La hora corregida va al lado de la marcada, con su margen. La original no se toca.
- Entre dos relojes, si los márgenes se tocan, el orden no se sabe. En el mismo reloj se conserva, si nadie lo ajustó en el medio.
- Hecho, deducción y hueco van separados, y un «quizás» lleva el nombre de su hueco.
- Cuando algo cambia, queda escrito qué se creía, por qué cambió y desde cuándo se sabe.

> **Fuente:** la secuencia y qué recursos participaron, de RS.AN-03, y que se registren los hechos hallados y lo que se hizo, de RS.AN-06, en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Mantener la línea de tiempo al día, con horas en UTC y la fuente de cada dato, de «Correlate Events and Document Timeline», en los [Playbooks de CISA](https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf), que solo se enlazan. Las tres palabras y las cinco columnas son propias.
