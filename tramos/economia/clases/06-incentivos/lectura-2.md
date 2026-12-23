# La regla elige el trabajo (8 min)

En los viveros, el premio cambió cuántos avisos llegaban. En una mesa de seguridad, donde no alcanza el tiempo para todo, una regla cambia algo más: **qué casos se atienden y cuáles quedan**.

## Un día de cien minutos

**Caso ficticio.** Los montos son inventados y van sin moneda. En una escuela de idiomas, Vera atiende los pedidos de seguridad. Hoy tiene 100 minutos y cinco casos. Cada caso se resuelve entero o no se toca. El daño es lo que se pierde si no se atiende hoy:

| Caso | Minutos | Daño que evita atenderlo hoy |
| --- | --- | --- |
| P | 10 | 5 |
| Q | 20 | 10 |
| R | 30 | 20 |
| S | 70 | 300 |
| T | 40 | 15 |

Entre todos evitarían 350, pero llevan 170 minutos. Algo va a quedar.

### Regla 1: cantidad de casos cerrados

Conviene ir del más corto al más largo: P, Q, R y T. Son 100 minutos justos y 4 casos. Evitan 50. **Queda sin atender S, con 300.**

Vera cerró cuatro de cinco y el informe se ve muy bien. El caso que importaba sigue abierto.

### Regla 2: duración promedio, con un mínimo de dos casos

Acá gana el promedio más bajo. Conviene cerrar los dos más cortos, P y Q: promedio, 15 minutos.

¿Y con los 70 minutos que sobran? Cerrar R llevaría el promedio a 20. **Cualquier caso más largo que el promedio lo empeora**, así que esta regla premia parar. Evita 15 y quedan sin atender tres casos, con 335.

El mínimo está para que la regla no sea absurda. Sin él, lo mejor sería cerrar solo P.

### Regla 3: daño evitado

Ahora hay que buscar los casos que evitan más daño en 100 minutos. Sirve calcular el **daño por minuto**: daño dividido por minutos. Completá en tu hoja:

- daño por minuto de cada caso: P 0,5; Q 0,5; R ____; S ____; T ____;
- empezá por el más alto y sumá minutos. Los dos primeros llevan ____ minutos;
- daño que evitan: ____;
- casos que quedan sin atender y su daño: ____.

Guardá el resultado para el chequeo.

## Cuándo alcanza con ordenar

Ordenar por daño por minuto es una regla rápida, y las reglas rápidas pueden fallar cuando los casos se hacen enteros: a veces dejan minutos sueltos que no sirven para nada.

Hay una situación en la que sí es segura: **si al sumar en ese orden, sin saltear ninguno, se llenan justo los minutos disponibles**. Cada minuto quedó en uno de los casos que más rinden. Para poner otro caso hay que sacar minutos que rendían igual o más, así que ninguna otra jornada evita más daño.

Si no se llenan justo, hay que comparar combinaciones.

## Lo que queda afuera va en el informe

Las tres jornadas usan los mismos casos y a la misma persona. Lo único distinto es la regla. Por eso, junto al número que se premia conviene escribir siempre qué quedó sin atender.

También la tercera deja casos abiertos. **Una regla reparte los minutos, no los agrega.** Si lo que queda no se puede dejar, hace falta más tiempo o menos trabajo, y eso no se arregla con un premio.

> El caso, los números y la explicación son propios de esta clase.
