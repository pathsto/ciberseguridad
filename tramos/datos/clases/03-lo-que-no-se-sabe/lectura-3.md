# Buscar en una lista donde falta algo

## `IN` y `NOT IN`

Para comparar con varios valores a la vez se usa una lista. `dia IN ('sábado', 'domingo')` pregunta si el día es alguno de esos. `NOT IN` pregunta si **no es ninguno**. Sigue el caso ficticio del mariposario:

```text
sqlite> SELECT dia FROM mediciones WHERE dia NOT IN ('sábado', 'domingo');
dia
---------
lunes
martes
miércoles
jueves
viernes
```

Hasta acá, sin sorpresas. La columna `dia` está completa y la lista también.

## Un NULL adentro de la lista

Probemos con una lista a la que le falta un valor:

```text
sqlite> SELECT dia FROM mediciones WHERE dia IN ('lunes', NULL);
dia
-----
lunes
sqlite> SELECT dia FROM mediciones WHERE dia NOT IN ('lunes', NULL);
sqlite>
```

`IN` trae el lunes. `NOT IN` no trae **ninguna** fila, ni siquiera el martes. Tampoco avisa nada. Para entenderlo, mirá qué da cada condición, en lugar de mirar solo qué filas salen:

```text
sqlite> SELECT dia, dia IN ('lunes', NULL) AS esta, dia NOT IN ('lunes', NULL) AS no_esta FROM mediciones;
dia        esta    no_esta
---------  ------  -------
lunes      1       0
martes     -null-  -null-
miércoles  -null-  -null-
jueves     -null-  -null-
viernes    -null-  -null-
sábado     -null-  -null-
domingo    -null-  -null-
```

Leé la lista así: «lunes y otro día que no sé cuál es».

- **¿El lunes está en la lista?** Sí. Ya apareció; el otro no importa.
- **¿El martes está en la lista?** No se sabe. El otro podría ser martes.
- **¿El martes no está en la lista?** Tampoco se sabe, por lo mismo.

`NOT IN` equivale a varios «distinto de» unidos con `AND`: `dia <> 'lunes' AND dia <> NULL`. La segunda parte es siempre desconocida. Con lo que viste en la lectura 2, el resultado puede ser falso o desconocido. **Nunca verdadero.** Y `WHERE` solo deja pasar lo verdadero.

## `IN` tiene el mismo problema, pero no se nota

Con `IN`, el martes también da desconocido. No sale, que es lo que uno esperaba, y parece que la base ignoró el NULL. La página que vas a leer en la práctica lo cuenta así, que `IN` lo ignora. Para saber qué filas salen de ese `IN`, alcanza. Para entender por qué `NOT IN` se queda vacío, no: el resultado del martes no era «no», era «no se sabe».

## Una respuesta vacía no es una respuesta

Cuando una consulta no trae nada, hay al menos dos explicaciones:

1. No hay ninguna fila que cumpla la condición. Es una respuesta.
2. La condición no puede dar verdadero para ninguna fila. No contestó nada.

En la consola se ven iguales. Para separarlas:

- **buscá una fila que debería salir** y mirá qué da la condición en esa fila, como hicimos con el martes: un 0 y un `-null-` no dicen lo mismo;
- **sumá los grupos** y compará con el total;
- **preguntá si falta algún dato** en cada columna que usa la condición, con `IS NULL`.

## Para decidir sin ayuda

Caso ficticio. En un depósito, la consulta que busca cajas sin revisar lleva tres semanas sin traer nada. Quien la mira cada lunes anota: «Todo revisado».

Antes del chequeo escribí qué dos cosas pueden estar pasando, qué harías para distinguirlas y qué pondrías en la planilla mientras tanto. La lectura no lo resuelve.

## Para llevarte

- NULL quiere decir que falta el valor. No es cero, no es un texto vacío y no dice por qué falta.
- `WHERE` deja pasar solo lo verdadero. Lo falso y lo desconocido quedan afuera, sin aviso.
- Lo que falta se pide con `IS NULL`. Si entra o no en tu respuesta lo decide la pregunta.
- Sumá los grupos y compará con el total. Que la suma dé no alcanza: todavía pueden estar mal repartidos.
- Antes de creerle a una respuesta vacía, buscá una fila que debería salir.

> **Fuente:** qué dan `IN` y `NOT IN` con un NULL en la lista, de la tabla del §8 de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), del proyecto SQLite, de dominio público. El ejercicio de `IN` con NULL y su explicación, de [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los casos y las tablas son propios.
