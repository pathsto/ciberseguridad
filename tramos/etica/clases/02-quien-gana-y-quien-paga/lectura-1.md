# Lo que un promedio no muestra

## Un caso resuelto

Caso ficticio. Una empresa quiere cambiar el recorrido de un colectivo. Esta es la ficha:

1. Cada mañana viajan 100 personas: 80 suben en el centro, 15 en el barrio Norte y 5 en un paraje rural.
2. El recorrido nuevo va más directo por el centro y llega al paraje al final.
3. Los minutos de viaje de cada grupo son estos:

| Grupo | Personas | Hoy | Recorrido nuevo |
| --- | --- | --- | --- |
| Centro | 80 | 20 | 15 |
| Barrio Norte | 15 | 30 | 30 |
| Paraje | 5 | 40 | 70 |

4. Las cinco personas del paraje van a la escuela, que empieza a las 8. Hoy llegan 7:50. Con el recorrido nuevo llegarían 8:20.
5. El recorrido se puede volver a cambiar cualquier lunes.

La empresa escribe: «El viaje promedio baja de 22,5 a 20 minutos».

## La cuenta está bien

Los grupos tienen distinto tamaño. Por eso se multiplica cada tiempo por su cantidad de personas, se suma todo y se divide por el total:

- **Hoy:** 80 × 20 + 15 × 30 + 5 × 40 = 2250. Dividido 100, **22,5**.
- **Nuevo:** 80 × 15 + 15 × 30 + 5 × 70 = 2000. Dividido 100, **20**.

Hay un atajo que falla: sumar 15, 30 y 70 y dividir por tres. Da 38,3, porque trata al paraje como si tuviera tanta gente como el centro.

## Y falta la mitad de la historia

El promedio contesta una pregunta útil: sumando a todos, ¿se viaja más o menos? No contesta **a quién le tocó**. Para eso hace falta una fila por grupo:

| Grupo | Qué gana | Qué pierde | Líneas |
| --- | --- | --- | --- |
| Centro, 80 | 5 minutos por viaje | Nada que muestre la ficha | 1 y 3 |
| Barrio Norte, 15 | Nada que muestre la ficha | Nada que muestre la ficha | 1 y 3 |
| Paraje, 5 | Nada que muestre la ficha | 30 minutos por viaje, y llega tarde a la escuela | 1, 3 y 4 |

La pérdida del paraje es de 30 minutos por persona. En el promedio casi no se ve, porque son 5 de 100.

Esto no prueba que el recorrido nuevo esté mal. Muestra que «mejoramos el viaje» esconde una decisión: 80 personas ganan 5 minutos y 5 pierden 30. Quien decide tiene que poder decirlo así.

## No cambiar también es una opción

La primera columna de tiempos es **hoy**, y no está de adorno. Sin ella no se sabe quién gana ni quién pierde. Y quedarse como hoy tampoco es gratis: las 80 personas del centro siguen viajando 5 minutos más de lo que podrían.

El *Green Book*, la guía del Tesoro del Reino Unido para comparar propuestas públicas, lo pide así: seguir como hasta ahora se compara siempre junto con las demás opciones, con sus propios costos, beneficios y riesgos.

> **Fuente:** adaptado de «Business as usual» y «Selecting a shortlist of options», en [The Green Book (2026)](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), de HM Treasury, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), en inglés. Cambios: traducción y resumen de dos ideas. El caso y los números son propios.
