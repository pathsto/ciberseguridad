# Lo que evita y lo que todavía deja (8 min)

Una medida de seguridad se ofrece por lo que evita. Pero después de pagarla queda una parte del riesgo, y esa parte también cuesta. Para compararla con otra hacen falta los dos números.

## Cuánto se pierde en promedio

**Caso ficticio.** En un club de remo, cada mes hay un 2 % de probabilidad de que un incidente deje los sistemas sin funcionar. Cuando pasa, cuesta 10 000 pesos en promedio.

1. **Incidentes por año.** 12 meses por 2 % da 0,24: más o menos uno cada cuatro años.
2. **Pérdida promedio por año.** 0,24 por 10 000 da 2400 pesos.

Casi ningún año se pierden 2400. En la mayoría no se pierde nada y en unos pocos, mucho más. El promedio sirve para comparar gastos que se repiten durante muchos años. Lo que no muestra está en la tercera lectura.

## Cuánto vale una medida

Al club le ofrecen una medida de 480 pesos por año que baja a la mitad la **frecuencia**: cuántos incidentes hay.

- **Lo que evita:** 1200 por año, la mitad de 2400. En promedio, eso es lo más que conviene pagar por ella.
- **Lo que todavía deja:** los otros 1200.

| | Costo de la medida | Pérdida promedio que queda | Total del año promedio |
| --- | --- | --- | --- |
| No hacer nada | 0 | 2400 | **2400** |
| Con la medida | 480 | 1200 | **1680** |

El club gasta 720 menos en un año promedio. También se llega por el otro camino: evita 1200 y cuesta 480, quedan 720. Es la misma cuenta escrita de dos maneras. Se usa una o la otra: sumar los 1200 evitados a los 720 cuenta dos veces lo mismo.

## Bajar la frecuencia o bajar el tamaño

Otra medida podría dejar la misma cantidad de incidentes y hacer que cada uno cueste la mitad. La cuenta es 0,24 por 5000: también quedan 1200.

En el promedio, las dos hacen lo mismo. En la vida del club, no. Con la primera hay más años tranquilos. Con la segunda, los mismos incidentes que antes, pero más chicos.

## Cuánto tiene que bajar para pagarse sola

«Baja la frecuencia a la mitad» es una estimación, y casi siempre la hace quien vende. Conviene saber cuánto puede fallar antes de que la medida deje de convenir.

La medida cuesta 480 y el riesgo entero, 2400. 480 dividido 2400 es **20 %**. Si baja la frecuencia justo un 20 %, evita 480 y el total vuelve a 2400: da lo mismo tenerla o no. Si baja menos, por el promedio no conviene.

Ese 20 % es un **valor límite**: el número en el que la decisión se da vuelta.

> **Fuente:** la idea de poner al lado del costo lo que se gana está en «Cost», del capítulo [Embracing Risk](https://sre.google/sre-book/embracing-risk/) de *Site Reliability Engineering*, de Marc Alvidrez y Mark Roth, Google, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es): solo enlace. Multiplicar cada valor por su probabilidad y sumar está en «Expressing uncertainty in quantitative terms», de [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), de HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: explicación con palabras propias. El caso y los números son propios.
