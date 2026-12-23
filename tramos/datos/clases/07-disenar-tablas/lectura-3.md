# Volver a unir y contar

## Partir es una promesa

Quien parte una planilla promete que no perdió nada. Se comprueba al revés: se unen las tablas y se compara el resultado con la planilla. Tienen que salir **las mismas filas, ni una más ni una menos**.

Así quedó la radio, que es ficticia: `personas(persona, telefono)`, `estudios(estudio, piso)`, `programas(programa, estudio)` y `equipo(programa, persona, funcion)`.

Cada tabla se llena desde la planilla. `SELECT DISTINCT` elige columnas y descarta las filas repetidas:

```sql
INSERT INTO estudios
SELECT DISTINCT estudio, piso FROM planilla;
```

Para unirlas se usa `JOIN`: por cada fila de una tabla busca en la otra las que cumplen la condición de `ON`, y arma una fila con las dos. Se empieza por `equipo`, que tiene una fila por cada una de la planilla:

```sql
SELECT equipo.programa, programas.estudio, estudios.piso,
       equipo.persona, personas.telefono, equipo.funcion
FROM equipo
JOIN programas ON programas.programa = equipo.programa
JOIN estudios ON estudios.estudio = programas.estudio
JOIN personas ON personas.persona = equipo.persona;
```

```text
programa  estudio  piso  persona  telefono  funcion
--------  -------  ----  -------  --------  -------
Faro      A        1     Beto     555-0132  opera
Faro      A        1     Lía      555-0131  conduce
Mareas    B        2     Ciro     555-0133  opera
Mareas    B        2     Lía      555-0131  conduce
Ronda     A        1     Beto     555-0132  opera
```

Son las cinco filas. El orden cambió, y no importa: una tabla no promete un orden.

## Una fila de más

Alguien propone solo dos tablas, porque «las dos tienen el estudio y con eso se unen»: `gente(persona, telefono, funcion, estudio)` y `grilla(programa, estudio, piso)`. Al unirlas por `estudio` salen seis:

```text
programa  persona  funcion
--------  -------  -------
Faro      Lía      conduce
Ronda     Lía      conduce
Faro      Beto     opera
Ronda     Beto     opera
Mareas    Lía      conduce
Mareas    Ciro     opera
```

Están las cinco originales. La que sobra dice que Lía conduce Ronda, y es falso. Agregar una fila también es perder información: ya no se sabe cuál es cierta.

¿Por qué pasó? En el estudio A hay dos personas y dos programas. La columna que comparten las tablas no identifica una fila en ninguna de las dos, y salen todas las combinaciones. La regla práctica: **lo que queda en las dos partes, sea una columna o varias, tiene que ser la clave de una de ellas**. Así, cada fila encuentra una sola pareja.

## Comparar sin mirar a ojo

Con cinco filas alcanza con leer. Con miles, no. `A EXCEPT B` devuelve las filas de A que no están en B. Conviene correr dos, una en cada sentido, y además contar:

| Comprobación | Qué encuentra | Qué se le escapa |
| --- | --- | --- |
| planilla `EXCEPT` unida | Filas que faltan | Las que sobran |
| unida `EXCEPT` planilla | Filas que sobran | Las repetidas: `EXCEPT` las muestra una sola vez y, si ya estaban en la planilla, ninguna |
| `count(*)` en las dos | Que no hay la misma cantidad | Cuáles son: una que falta y otra que sobra se compensan |

Si la planilla no tiene filas repetidas, las dos consultas vacías y la misma cuenta alcanzan para decir que son las mismas filas.

## Lo que esa comparación no prueba

Volvé a `persona → funcion`. Hoy cada persona cumple siempre la misma función. Si alguien guarda `funcion` en `personas`, al unir salen las cinco filas de siempre. El error aparece el día que Lía opera un programa: hay un solo lugar y dos valores. **La comparación dice que hoy no se perdió nada. Que el diseño aguante mañana lo dicen las reglas.**

También hay que mirar qué hecho dice cada columna. El estudio de un programa y el estudio desde donde salió la emisión del 3 de marzo pueden tener el mismo valor y ser dos hechos. Si el programa se muda, el primero cambia y el segundo no.

## Para decidir sin ayuda

La radio suma un programa, Alba, que hace Ciro. Todavía no tiene estudio: esa casilla queda vacía (`NULL`). Partís la planilla, ahora de seis filas, en las mismas cuatro tablas y corrés la unión de arriba. ¿Cuántas filas salen? ¿Qué cambiarías, en las tablas o en la consulta? Escribilo antes del chequeo.

## Para llevarte

- Un dato escrito en varias filas se puede contradecir, no tiene dónde ir si falta el resto y se va con lo que se borra.
- Las reglas dicen qué columna determina a cuál. Las filas pueden descartarlo, no probarlo.
- Cada columna depende de la clave: de toda, y sin pasar por otra columna.
- Partir termina cuando volviste a unir y salieron las mismas filas. Eso prueba que no perdiste nada hoy, no que el diseño sea bueno.

> **Fuente:** la condición para partir sin perder, de [Lossless join decomposition](https://en.wikipedia.org/wiki/Lossless_join_decomposition), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y versión simplificada para dos tablas. `JOIN`, `DISTINCT` y `EXCEPT`, de [SELECT](https://www.sqlite.org/lang_select.html), en la documentación de SQLite, de dominio público. El caso y las salidas son propios: se corrieron en SQLite 3.51.0.
