# Trabajos que se hacen enteros (8 min)

Lidia tenía que elegir uno. Lo común es que entren varios, y ahí la mejor alternativa ya no es un trabajo: es una **combinación**. Además, muchos trabajos no sirven a medias. Media mudanza de servidor no ahorra media mudanza.

## Dos reglas rápidas

Cuando hay varios trabajos y un tope de horas, es tentador usar una de estas dos reglas:

- **Por el que más ahorra.** Se elige el de mayor ahorro, después el siguiente que entre, y así.
- **Por ahorro por hora.** Se divide el ahorro por las horas que lleva. Se empieza por el que más rinde y se sigue con los que entren.

La segunda parece mejor, porque tiene en cuenta el tamaño. Veamos si alcanza.

## Un caso para completar

**Caso ficticio.** Un club de astronomía tiene 10 horas para ordenar sus sistemas. Hay tres trabajos y cada uno se hace entero o no se hace:

| Trabajo | Horas | Ahorro por año | Ahorro por hora |
| --- | --- | --- | --- |
| P | 6 | 66 | 11 |
| Q | 5 | 52 | 10,4 |
| R | 5 | 50 | 10 |

**Por el que más ahorra:** P ocupa 6 horas. Quedan 4 y no entra nada más. Total: 66.

**Por ahorro por hora:** P también es el que más rinde. Total: 66.

Las dos reglas dicen P. Ahora completá en tu hoja la única combinación de dos trabajos que entra en 10 horas:

- trabajos: ____ y ____;
- horas: ____;
- ahorro por año: ____.

Guardá el resultado para el chequeo.

## Por qué falla la regla

La regla por hora elige bien cada paso, pero no mira lo que sobra. Acá deja 4 horas que no le sirven a nadie. Esas horas perdidas también cuentan.

Si los trabajos se pudieran cortar en pedazos, y cada pedazo ahorrara su parte, ordenar por ahorro por hora daría siempre lo mejor: se llenarían las 4 horas con una parte de Q. Cuando se hacen enteros, no hay garantía. A veces acierta y a veces no, y **la regla no te avisa cuál de las dos pasó**.

En matemática esto se conoce como **problema de la mochila** (*knapsack problem*): cosas enteras, cada una con un peso y un valor, y un peso máximo.

## La lista completa

Con pocos trabajos hay un camino seguro: escribir todas las combinaciones, tachar las que no entran y comparar el resto.

1. **Seguí un orden.** Primero de a uno; después los pares, dejando quieto el primero y recorriendo los que siguen; después de a tres.
2. **Sumá primero las horas.** Si no entra, tachala sin sumar el ahorro.
3. **Tachá de a grupos.** Si dos trabajos ya se pasan del tope, sumarles otro no lo arregla.

Con 5 trabajos hay 31 combinaciones posibles, y tachando de a grupos se hacen a mano. Con 10 ya son 1023: ahí conviene que las arme un programa. La regla por hora sigue sirviendo para tener una primera idea. Lo que no puede hacer es asegurarte que es la mejor.

> **Fuente:** [Problema de la mochila](https://es.wikipedia.org/wiki/Problema_de_la_mochila), colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). De ahí salen la definición y el resultado de cuando los objetos se pueden partir. Cambios: resumen con palabras propias. El club, los números y los pasos para listar son propios.
