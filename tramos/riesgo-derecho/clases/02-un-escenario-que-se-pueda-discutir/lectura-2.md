# Un rango que dice de dónde sale

## Cuántas veces y cuántas horas (8 min)

La clase 3 de Introducción a la seguridad ordena riesgos con palabras: probabilidad alta, media o baja, y «incierta» cuando faltan indicios. Acá le ponés números a lo que sabés y dejás a la vista lo que no.

Para cada escenario se anotan dos cosas: **cuántas veces por año** pasa y **cuántas horas de trabajo** cuesta cada vez. Cada una lleva un mínimo, un máximo y su fuente. Una guía del NIST cuenta que, para algunos especialistas, un rango ayuda más que un número solo y probablemente acierte más.

**Ejemplo resuelto · caso ficticio.** En un vivero, el riego automático se apaga solo. Está anotado cada caso:

| | Año 1 | Año 2 | Año 3 |
|---|---|---|---|
| Veces | 2 | 5 | 3 |

Volver a regar a mano llevó entre 3 y 10 horas cada vez.

1. **Veces por año:** de 2 a 5. Son el año con menos y el año con más.
2. **Horas cada vez:** de 3 a 10. Son la vez más barata y la más cara.
3. **Horas por año:** el mínimo por el mínimo y el máximo por el máximo. De 2 × 3 = **6** a 5 × 10 = **50**.
4. **Fuente:** el registro del vivero, tres años completos.

El rango cuenta lo que se vio. No promete que el año que viene quede adentro: tres años son pocos.

## De dónde puede salir un número

- **De tu registro.** El menor y el mayor, como en el vivero. Si tenés pocos meses, podés llevar a un año el mes con menos y el mes con más. Es una cuenta ancha a propósito: supone doce meses como el más tranquilo, o doce como el peor. El rango queda ancho, y está bien: sabés poco.
- **De organizaciones parecidas.** Primero contá entre cuántas y durante cuánto. Ocho viveros anotaron 12 casos en 3 años: son 12 ÷ (8 × 3) = **0,5 por año** en cada uno, o sea, uno cada dos años.
- **De una opinión.** Sirve si decís de quién es y en qué se basa. «Entre 20 y 60 horas, según la encargada, por lo que llevó la mudanza anterior».
- **De ningún lado.** Entonces no hay número. Escribí **sin dato** y qué dato faltaría.

## Cero casos no es cero riesgo

El vivero nunca tuvo un incendio en tres años. Eso permite escribir «0 casos en 3 años». No permite escribir «pasa 0 veces por año, como máximo». Lo que casi nunca pasa puede no aparecer en un registro corto. Para poner un máximo hace falta otra fuente, por ejemplo cuántos viveros parecidos tuvieron uno.

Tampoco es lo mismo «0 casos anotados» que «nadie lo anota». En el primer caso alguien miró. En el segundo no hay dato.

**Completá una razón.** El vivero estrenó hace dos meses un programa que contesta consultas. El primer mes hubo que corregirle 1 respuesta; el segundo, 4. Alguien escribe: «Se equivoca 30 veces por año». Terminá en tu hoja: «En lugar de 30 yo escribiría de … a …, porque…».

> **Fuentes:** NIST, [IR 8286A Rev. 1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf) (2025), página 50, en inglés: por qué usar rangos. Adaptado de [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), del National Cyber Security Centre del Reino Unido, pasos 6 y 7: mirar organizaciones parecidas y no dar una certeza que no se tiene. Contiene información del sector público con licencia [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, síntesis, las reglas para armar el rango y los casos.
