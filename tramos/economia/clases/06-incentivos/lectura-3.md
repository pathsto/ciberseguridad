# Una segunda medida que mire lo que falta (8 min)

Premiar el daño evitado parece resolver todo. Pero alguien tiene que anotar cuánto daño evita cada caso. Si lo anota la misma persona que cobra el premio, alcanza con escribir un número más grande.

**Casi toda medida con premio deja alguna forma de quedar bien sin ayudar.** En esta clase le decimos trampa (*gaming*). Conviene buscarla antes de que la encuentre otro.

## Dónde buscar la trampa

Hay cuatro lugares para mirar:

- **Elegir.** Se hacen los casos que suman y se dejan los que importan. Es lo que pasaba en la lectura anterior.
- **Cerrar sin resolver.** El caso figura cerrado y el problema sigue.
- **Partir.** Un trabajo se anota como dos.
- **Cambiar la anotación.** Se escribe más daño, menos minutos u otra categoría, o se saca de la lista lo que sale mal.

En las tres últimas, la jornada es la misma o peor y el número sube. Por eso no alcanza con mirar el número.

## La segunda medida

Una **segunda medida** sirve si **empeora cuando alguien usa la trampa**. No hace falta que sea complicada:

| Se premia | Trampa | Segunda medida |
| --- | --- | --- |
| Casos cerrados | Cerrar sin resolver | Cuántos se vuelven a abrir |
| Casos cerrados | Elegir los fáciles | El caso más grave que sigue abierto |
| Daño evitado, según lo que anota quien atiende | Anotar de más | El daño que estima otra área, sin premio, en una muestra |

Una que mira lo mismo no ayuda. Si se premia la cantidad de casos cerrados por día, agregar la cantidad por semana no muestra nada nuevo.

También importa **quién anota**. Es mejor que sea alguien sin premio, o un registro que se hace solo. Y no hace falta sumar diez medidas. Cada una lleva trabajo, y vigilar de más puede enojar a quienes trabajan bien y terminar en peor trabajo.

## Dos equipos con metas opuestas

A veces no hay trampa: hay dos reglas que chocan. En un capítulo de *Site Reliability Engineering*, gente de Google cuenta un caso así. Al equipo que desarrolla se lo evalúa por la velocidad con que saca cambios. Al que cuida el servicio, por que no se caiga. Uno empuja para cambiar mucho; el otro, para cambiar poco. Los dos hacen bien lo que se les pide.

Lo que hicieron fue acordar un número común, el **presupuesto de errores** (*error budget*): cuánto puede fallar el servicio en un trimestre. Lo mide el sistema de monitoreo, no uno de los equipos. Mientras quede presupuesto, se sacan cambios. Si se gasta, se frenan. Ahora a los dos les conviene cuidarlo, y la discusión deja de depender de quién insiste más.

## Un caso para decidir

**Caso ficticio.** Un archivo de radio contrata a una empresa para que haga copias de seguridad de sus 20 sistemas. Le paga más si el **porcentaje de copias que terminan sin error** es alto. En mayo, de 20 copias por noche terminan bien 18. En junio, la empresa saca de la lista los dos sistemas que siempre fallan.

Calculá en tu hoja el porcentaje de mayo y el de junio. ¿Mejoró algo para el archivo? ¿Qué segunda medida lo mostraría?

Las respuestas van en el chequeo.

## Para llevarte

- Preguntá cuál es la forma más barata de subir el número. Es lo que conviene prever.
- Junto a cada medida, escribí qué queda sin atender.
- La segunda medida tiene que empeorar cuando alguien usa la trampa, y es mejor que la anote alguien sin premio.
- Si la regla hace convenir una conducta, cambiar a la persona no cambia lo que conviene.

> **Solo consulta:** el caso de los dos equipos es de «Motivation for Error Budgets», en el capítulo 3 de [Site Reliability Engineering](https://sre.google/sre-book/embracing-risk/), de Marc Alvidrez y Mark Roth, en inglés. Que vigilar de más puede salir mal lo dice la sección 6.10 de [La Economía 1.0](https://books.core-econ.org/the-economy-v1/book/es/text/06.html#610-principales-y-agentes-interacciones-con-base-en-contratos-incompletos), del equipo CORE Econ. Los cuatro lugares para buscar, la tabla y el archivo de radio son propios.
