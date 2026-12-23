# Escribir la unión y contar (9 min)

Para comparar con tu tabla:

- **red, 20:00:00.** Nadie. El préstamo terminó justo a esa hora, y «hasta» no entra. Sin identidad.
- **ingresos, 16:30:00.** `caja (compartida)`. Dudoso.
- **agente, 16:00:00.** Actuó `ayudante`; a pedido de quién queda vacío, porque `P-4` acaba de terminar. Es del grupo «una identidad»: se sabe quién actuó.

## De las reglas al SQL

La tabla `eventos` tiene una fila por línea de registro. Queremos una fila por evento, con su identidad al lado. Como los eventos sin identidad también tienen que verse, la unión es un `LEFT JOIN`: conserva todas las filas de la izquierda, y pone `NULL` donde no encontró pareja.

```sql
SELECT e.id, a.identidad AS quien
FROM eventos AS e
LEFT JOIN identidades AS a
    ON a.fuente = e.fuente
    AND a.nombre = COALESCE(e.actor, e.origen)
    AND a.desde <= e.hora
    AND (a.hasta IS NULL OR e.hora < a.hasta)
```

Cada condición es una regla de la primera lectura:

- **La fuente y el nombre** van juntos. Sin la fuente, dos cuentas que se llaman igual en sistemas distintos se mezclan.
- **`COALESCE(e.actor, e.origen)`** da el primero de los dos que no es `NULL`: la cuenta que actuó y, si la línea no trae ninguna, la dirección desde la que se actuó. Los registros de red suelen traer solo la dirección.
- **`a.desde <= e.hora`** deja entrar la primera hora. **`e.hora < a.hasta`** deja afuera la última.
- **`a.hasta IS NULL OR`** conserva lo vigente. Comparar una hora con `NULL` no da verdadero ni falso, así que sin esta parte se perderían justo las cuentas que hoy están en uso.

`BETWEEN` parece más corto y falla en dos lugares: incluye las dos puntas y no sabe qué hacer con un «hasta» vacío.

Las horas se comparan como texto. Funciona porque todas están en UTC y escritas igual, con año, mes, día, hora, minuto, segundo y una `Z` al final. Con dos formas mezcladas, daría resultados equivocados sin avisar.

Para saber a pedido de quién se hizo, se vuelve a unir la misma tabla con otro nombre corto, por ejemplo `p`, y con `e.en_nombre_de` como nombre.

## Qué filas entran

- **Las señales, no.** En estos datos, cada fuente de cada equipo manda una señal por hora para avisar que sigue funcionando. Está en `eventos` con `accion` igual a `señal`. No es un acto de nadie: se deja afuera de la unión y también del total.
- **Las líneas repetidas, sí.** Si una línea es igual a otra anterior de la misma fuente, la columna `repite` guarda el id de la primera. Cada una se une y se cuenta como cualquier fila. Eso sí: dos líneas iguales no prueban que algo pasó dos veces.

## La cuenta de control

Al terminar, se cuenta:

**una identidad + sin identidad + dudosos = todos los eventos**

Y se compara la cantidad de filas con la de eventos distintos:

| Qué se ve | Qué pudo pasar |
| --- | --- |
| Más filas que eventos distintos | Un evento encontró dos parejas: hay períodos que se pisan, o falta la condición de la fuente |
| Menos eventos distintos que el total | Se perdieron algunos: por ejemplo, con un `INNER JOIN` o con una condición de fechas en `WHERE` |
| Todo coincide | Cada evento salió una vez y está en un solo grupo |

La última fila dice menos de lo que parece. La cuenta mira **cuántos**, no **quiénes**. Si alguien anotó mal la hora de un cambio de dueño, los eventos de ese rato van a la persona equivocada y el total sigue cerrando. Tampoco avisa si se pisan dos períodos y no hubo ningún evento justo ahí. Para lo primero hay que volver a los papeles. Para lo segundo, se compara la tabla de identidades con ella misma; en la práctica vas a tener la consulta.

## Para decidir sin ayuda

Caso ficticio. Un club de remo une 340 eventos. Informa: «310 con una identidad, 22 sin identidad y 8 dudosos. Son 340 y ninguno sale dos veces. Las 310 atribuciones son correctas». En la tabla, la baja de una cuenta dice `2026-05-04T18:00:00`, sin zona horaria.

Escribí qué parte del informe se sostiene, qué parte no y qué mirarías primero. La respuesta está al principio de la solución de la práctica: comparala cuando la abras.

## Para llevarte

- Un nombre identifica a alguien en una fuente y entre dos fechas. «Desde» entra, «hasta» no, y un «hasta» vacío es vigente.
- Lo que no se puede unir se deja sin unir, y se dice por qué. Una cuenta compartida es una sola identidad y sus eventos son dudosos.
- De un agente se guardan dos nombres: quién actuó y a pedido de quién.
- La cuenta de control encuentra eventos perdidos y repetidos. No encuentra una fecha mal anotada.

> **Fuente:** que un `LEFT JOIN` agrega una fila con `NULL` cuando no hay pareja, de [SELECT](https://www.sqlite.org/lang_select.html), §2.1; que `BETWEEN` incluye las dos puntas, de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), §6. Las dos páginas son del Proyecto SQLite, de dominio público. Cambios: resumen en español. La consulta, el taller y el club son propios.
