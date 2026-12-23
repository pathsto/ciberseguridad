# La primera explicación siempre encuentra pruebas (9 min)

**Caso ficticio.** Un museo de pueblo tiene esta alerta: «la cuenta `taller` descargó 90 fotos del archivo el domingo a las 23:10, fuera de horario». Lo primero que se le ocurre a cualquiera es que robaron la clave.

Entonces se buscan pruebas, y aparecen: la clave usada era la correcta, las 90 descargas tardaron cuatro minutos y era domingo a la noche. Tres pruebas. ¿Está resuelto?

No. Las tres se verían igual si alguien del museo hubiera estado preparando una muestra. No apoyan una explicación más que otra: **encajan con varias**.

## Poner las explicaciones a competir

Richards Heuer trabajó en la CIA y escribió un método para esto, el **análisis de hipótesis en competencia** (*analysis of competing hypotheses*). Hoy vas a leer sus primeros siete pasos. La idea central es corta:

1. Se escriben **todas** las explicaciones razonables antes de buscar.
2. Se arma una tabla: la evidencia en las filas y las explicaciones en las columnas.
3. Se busca lo que **contradice** a cada una, no lo que la apoya.
4. Queda la que menos cosas tiene en contra.

## El caso, resuelto

Cuatro explicaciones para el museo:

- **A.** Alguien preparaba una muestra, y era un trabajo previsto.
- **B.** Otra persona usó la clave de `taller`.
- **C.** Fue el programa de copias, que usa esa cuenta.
- **D.** La regla se equivocó de hora: leyó una hora de otra zona como si fuera la local.

En cada celda va una letra:

- **C**, compatible: encaja con esa explicación;
- **I**, incompatible: las dos cosas no pueden ser ciertas a la vez;
- **N**: esa explicación no dice nada sobre esto.

| Evidencia | A | B | C | D |
| --- | --- | --- | --- | --- |
| 1. La clave era la correcta | C | C | C | C |
| 2. Fueron 90 fotos en cuatro minutos | C | C | C | C |
| 3. El registro guarda la hora local y lo aclara: `23:10-03:00` | C | C | C | **I** |
| 4. En la lista de trabajos previstos, que está completa, no hay ninguno para ese domingo | **I** | C | C | C |
| 5. El registro del programa de copias, sin huecos, no muestra ninguna corrida ese día | C | C | **I** | C |

**Se lee primero por filas.** Las filas 1 y 2 tienen lo mismo en todas las columnas. Son ciertas y no ayudan a elegir. Heuer lo compara con la fiebre: dice que alguien está enfermo y no dice de qué. Una prueba vale por lo que **separa**.

**Después, por columnas.** A, C y D tienen algo en contra. B, no: **queda en pie**.

Fijate qué hizo el trabajo. No fueron las tres pruebas del comienzo, sino tres que hablaban de las otras explicaciones.

## «En pie» no es «probada»

Que B quede en pie quiere decir que se intentó descartarla junto con las demás y no se pudo. No dice quién fue, y puede faltar una explicación que nadie escribió. Por eso conviene pensar varias al comienzo: la que no está en la tabla no puede ganar.

Hay otra diferencia que Heuer marca y que se usa todo el tiempo:

- **Sin pruebas a favor:** todavía no encontraste nada que la apoye. **Sigue en la tabla.**
- **Descartada:** encontraste algo que la contradice. **Cae.**

«No vi ningún trabajo previsto» puede ser cualquiera de las dos. Si le preguntaste a una persona y no se acordaba, falta mirar. Si buscaste en una lista completa, donde tendría que estar, cae. La fila 4 vale por eso: dice dónde se buscó y que la lista está completa.

Antes del chequeo, tapá la tabla y decí de memoria qué fila descartó a cada explicación y por qué las dos primeras no sirvieron.

> **Solo consulta:** el método, la comparación con la fiebre y la diferencia entre no probada y descartada son del capítulo 8 de [Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/static/Psychology-of-Intelligence-Analysis.pdf), de Richards J. Heuer, Jr., en inglés. Paráfrasis: el libro avisa que puede tener derechos reservados. El museo, su tabla y la regla de «lista completa» son propios de esta clase.
