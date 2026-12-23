# Solución: las notas de Delfina

Las equivocadas son la **2**, la **5** y la **9**. Las salidas son de una corrida con SQLite 3.51.0.

## Las tres equivocadas

**2. No sale con un 0: no sale.** `GROUP BY` arma los grupos con las filas que hay, y de esa torre no hay ninguna. **Evidencia:** la torre del Faro es del taller, no tuvo visitas en agosto y el resumen tiene cuatro filas, sin ella. **Prueba mínima:** `SELECT torre, COUNT(*) FROM visitas WHERE torre = 'Faro' GROUP BY torre;` no devuelve ninguna fila. Ojo con sacar el `GROUP BY`: `SELECT COUNT(*) FROM visitas WHERE torre = 'Faro';` sí devuelve un 0, porque sin grupos el resultado tiene siempre una fila. **Qué hacía falta para darse cuenta:** preguntar de qué fila saldría ese 0. Para que aparezca hay que partir de una lista de torres y unirla con las visitas.

**5. Cuenta visitas con nombre, no personas.** **Evidencia:** en la tabla hay dos nombres, Elsa y Bruno, y seis visitas que tienen uno. **Prueba mínima:** `SELECT COUNT(relojero), COUNT(DISTINCT relojero) FROM visitas;` da 6 y 2. Y tampoco 2 es seguro como cantidad de personas: en las dos visitas sin nombre pudo haber ido alguien más. **Qué hacía falta:** completar «una fila es…». Una fila es una visita, así que sin `DISTINCT` se cuentan visitas.

**9. Descarta minutos repetidos, no visitas repetidas.** **Evidencia:** las visitas 3 y 7 duraron 30 minutos cada una. Para `DISTINCT` son el mismo valor y suma uno solo. **Prueba mínima:** `SELECT SUM(DISTINCT minutos) FROM visitas LEFT JOIN repuestos ON repuestos.visita = visitas.id;` da 435, y `SELECT SUM(minutos) FROM visitas;` da 465. La diferencia son esos 30. Agrupada por torre daría bien, pero solo porque las dos visitas de 30 minutos son a torres distintas. **Qué hacía falta:** buscar dos visitas distintas con el mismo valor. Si los ocho valores fueran distintos, la consulta daría bien y el error seguiría ahí, esperando.

## Las correctas que se les parecen

- **1** es correcta: cada visita tiene una torre y cae en un solo grupo. 2 + 1 + 3 + 2 = 8.
- **3** es correcta y habla de la misma columna que la 5. Estar en el mismo grupo dice que a las dos filas les falta el dato, nada más.
- **4** y **6** son las dos correctas. La 4 pregunta por una torre y necesita la suma ya hecha. La 6 pregunta por una visita y se decide antes de sumar.
- **7** es correcta: la visita 1 tiene tres piezas y la 2, ninguna. No tiene el defecto de la 9, porque no propone un arreglo: describe qué filas quedan.
- **8** es correcta en SQLite. La mayoría de los otros motores rechaza la consulta.

Buscar «una equivocada por par» no alcanza: la 4 y la 6 son las dos correctas, y la 2 no tiene pareja.
