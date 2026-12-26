# El año muy malo (10 min)

Dos riesgos de una misma organización, en un año:

- en uno hay un 10 % de probabilidad de perder 10 000;
- en el otro, un 1 % de perder 100 000.

El promedio de los dos es 1000. Para quien cierra si pierde más de 50 000, no son iguales: solo el segundo la puede cerrar. The Green Book llama *tail risks* a esos resultados raros y muy costosos, y avisa que un rango o un percentil (el valor que cierta parte de los casos no pasa) muchas veces no los muestra bien.

Por eso, al lado del total promedio va otro número: **la probabilidad de perder más de un monto** que importe.

## Compararla con sorteos

Cuando en un año puede haber varios incidentes de distinto tamaño, esa probabilidad se busca simulando. La computadora sortea, mes por mes, si hay un incidente y cuánto cuesta. Se repite mil años y se cuenta en cuántos se pasó el monto. Para comparar medidas:

- **Los mismos sorteos para todas.** Si cada una tiene los suyos, no sabés si ganó por mejor o por suerte.
- **El promedio, a mano.** Pocos años muy caros lo mueven, y mil sorteos pueden cambiar el orden.
- **Repetir.** Si una misma medida da 3 % una vez y 4 % otra, una diferencia de 0,3 puntos con su rival no dice cuál es mejor. En ese caso no se ordenan.

Y si en mil años no pasó nunca, tampoco quiere decir que no pueda pasar.

## Un seguro cambia quién paga

Un seguro no evita incidentes. Cambia quién paga una parte. Cuatro palabras:

- **Prima** (*premium*): lo que se paga cada año, haya o no incidentes.
- **Franquicia** o deducible (*excess* o *deductible*): la parte de cada incidente que paga siempre la organización.
- **Tope** (*limit*): lo máximo que paga el seguro.
- **Exclusión** (*exclusion*): una situación en la que no paga.

Con una franquicia de 10 000 y un tope de 50 000 por incidente:

| Pérdida | Paga el seguro | Paga la organización |
| --- | --- | --- |
| 8000 | 0 | 8000 |
| 45 000 | 35 000 | 10 000 |
| 90 000 | 50 000 | **40 000** |

En la última fila, el seguro llega a su tope y el resto vuelve a la organización.

Si la prima es más alta que lo que el seguro paga en promedio, el año promedio sale más caro. Puede convenir igual a quien no soporta el año muy malo. Pero esa protección vale **solo si paga**: hay que leer qué excluye la póliza y qué pide tener en orden.

## Un caso para decidir

**Caso ficticio.** Una imprenta tiene, como mucho, un incidente por año. La probabilidad es 5 % y siempre cuesta 80 000. Mira tres opciones y va a elegir una sola:

| | Costo por año | Qué hace |
| --- | --- | --- |
| A, una medida | 1000 | Baja la probabilidad a la mitad |
| B, un seguro | 3500 | Franquicia de 20 000 y tope de 100 000 |
| C, otro seguro | 2000 | Franquicia de 10 000 y tope de 30 000 |

Los dos seguros pagan si la imprenta cumple lo que piden, y lo cumple.

¿Cuál elegirías si la imprenta cierra al pagar más de 40 000 por incidentes en un año? ¿Y si puede pagar 80 000 sin problemas? Hacé las cuentas y escribí tus razones. Van en el chequeo.

## Para llevarte

- Una medida vale lo que evita. Compará costo más pérdida que queda.
- Dos medidas juntas evitan menos que la suma: la segunda actúa sobre lo que dejó la primera.
- El promedio no muestra el año muy malo: buscá la probabilidad de pasar el monto que importa.
- Un seguro cambia quién paga, hasta su tope y si se cumple la póliza.

> **Fuente:** los resultados raros y muy costosos están en «Expressing uncertainty in quantitative terms», de [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), de HM Treasury. Las exclusiones, en [Understanding cyber insurance policies](https://www.ncsc.gov.uk/collection/cyber-insurance-what-you-need-to-know/understanding-cyber-insurance-policies), del NCSC, el centro de ciberseguridad del Reino Unido. Los dos con [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: resumen y traducción. Los casos, los números y los cuidados al comparar sorteos son propios.
