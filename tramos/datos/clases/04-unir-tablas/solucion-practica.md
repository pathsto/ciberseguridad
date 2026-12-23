# Una resolución de referencia

Las salidas son de la consola de SQLite 3.51.0, con los archivos del laboratorio. Si tus filas salen en otro orden, no hay nada que corregir. Desde la versión 3.53, la consola alinea los números a la derecha.

## 1. Seguir «Combining Data»

1. 3 lugares × 8 visitas = 24 parejas.
2. Ocho: tres de DR-1, cuatro de DR-3 y una de MSK-4. Lo muestra la segunda consulta de la página.
3. Porque el `NULL` está en la fecha, y la condición compara el nombre del lugar. Un `NULL` deja afuera a una fila solo si está en lo que se compara.
4. No se perdió nada. Había ocho visitas y cada una sale una vez; los tres lugares aparecen. No alcanza con ver «ocho y ocho»: hay que mirar que los `id` sean distintos.
5. Con el LEFT JOIN. La página lo dice al pasar: las diferencias aparecen en los *outer joins*, y el LEFT JOIN es uno.

## 2 y 3. Las flechas y las consultas

Hay seis flechas: 101, 103 y 108 a Lucía (21); 102 a Martín (22); 105 a Martín (24); 107 a Olga (23).

Sin flecha quedan tres préstamos: 104 y 109 porque tienen `NULL`, y 106 porque el 29 no está en `socios`. Y dos socios: Tobías (25) y Renata (26).

| Consulta | Filas | De dónde salen |
| --- | --- | --- |
| Todas las parejas | 54 | 9 × 6 |
| INNER JOIN | 6 | seis flechas |
| LEFT JOIN desde préstamos | 9 | 6 + 3 préstamos sin flecha |
| LEFT JOIN desde socios | 8 | 6 + 2 socios sin flecha |
| Solo préstamos sin socio | 3 | 104, 106 y 109 |
| Solo socios sin préstamos | 2 | 25 y 26 |

En el LEFT JOIN desde préstamos no se ven Tobías ni Renata. En el que empieza por socios no se ven los préstamos 104, 106 y 109. Ninguno de los dos muestra todo.

Una forma de escribirlas, en el orden de los archivos:

```sql
SELECT p.id, p.equipo, s.nombre
FROM prestamos AS p
JOIN socios AS s ON p.socio = s.numero;

SELECT p.id, p.equipo, s.nombre
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero;

SELECT s.numero, s.nombre, p.equipo
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero;

SELECT p.id, p.equipo, p.socio
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero
WHERE s.numero IS NULL;

SELECT s.numero, s.nombre
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero
WHERE p.id IS NULL;
```

Hay otras que también valen. En la última se puede preguntar por `p.socio IS NULL` en vez de `p.id IS NULL`: si hubo pareja, ninguna de las dos está vacía. La cuarta muestra por qué conviene pedir también la columna `socio`:

```text
┌─────┬───────────────┬───────┐
│ id  │    equipo     │ socio │
├─────┼───────────────┼───────┤
│ 104 │ Reflector 200 │ NULL  │
│ 106 │ Montura       │ 29    │
│ 109 │ Trípode       │ NULL  │
└─────┴───────────────┴───────┘
```

En 104 y 109 falta el dato. En 106 hay un dato que no corresponde a nadie de la lista: puede ser un error al escribir o alguien que ya no figura. La consulta no dice cuál.

Las tres diferencias:

- **INNER (6) y LEFT desde préstamos (9):** los tres préstamos sin socio.
- **INNER (6) y LEFT desde socios (8):** los dos socios sin préstamos.
- **Los dos LEFT (9 y 8):** comparten las seis parejas y difieren en qué lista conservan entera.

**Con `s.barrio IS NULL`** salen cuatro filas. La de más es la 107: Olga existe y tiene el préstamo, pero su barrio está vacío en la tabla. Ese `NULL` no lo puso la unión.

## 4. Unir por la columna equivocada

Los préstamos 102 y 105 dicen «Martín» y hay dos Martín, así que cada uno tiene dos flechas:

```text
┌─────┬───────────────┬─────────┬────────┬────────┐
│ id  │    equipo     │ anotado │ numero │ nombre │
├─────┼───────────────┼─────────┼────────┼────────┤
│ 101 │ Reflector 130 │ Lucía   │ 21     │ Lucía  │
│ 102 │ Refractor 80  │ Martín  │ 22     │ Martín │
│ 102 │ Refractor 80  │ Martín  │ 24     │ Martín │
│ 103 │ Binoculares   │ Lucía   │ 21     │ Lucía  │
│ 105 │ Refractor 102 │ Martín  │ 22     │ Martín │
│ 105 │ Refractor 102 │ Martín  │ 24     │ Martín │
│ 107 │ Cámara        │ Olga    │ 23     │ Olga   │
│ 108 │ Ocular 25 mm  │ Lucía   │ 21     │ Lucía  │
│ 109 │ Trípode       │ Renata  │ 26     │ Renata │
└─────┴───────────────┴─────────┴────────┴────────┘
```

Nueve filas para nueve préstamos, pero faltan el 104 (Iván) y el 106 (Saúl), y sobran dos parejas de Martín. Dos que faltan y dos que sobran se compensan. Los que no encontraron:

```sql
SELECT p.id, p.equipo, p.anotado
FROM prestamos AS p
LEFT JOIN socios AS s ON p.anotado = s.nombre
WHERE s.numero IS NULL;
```

| Unión | Con socio | Sin socio | Suma | Préstamos | ¿Cierra? |
| --- | --- | --- | --- | --- | --- |
| Por número | 6 | 3 | 9 | 9 | Sí |
| Por nombre | 9 | 2 | 11 | 9 | No, sobran 2 |

**Con `DISTINCT`** quedan 7 filas, porque las dos de cada préstamo de Martín son iguales si no se pide el número. Ahora 7 + 2 = 9 y la cuenta cierra. No quedó arreglado: el resultado dice «102, Martín» y no hay forma de saber cuál de los dos. La unión por número sí lo dice: es el 22. La cuenta de control encontró el problema y `DISTINCT` lo tapó.

**El 109.** El nombre es una pista, no una prueba: puede haber otra Renata que no es socia. Le preguntaría a Renata o a quien prestó el trípode, y recién con esa respuesta cargaría el número 26.

## 5. El informe de accesos

**Las filas de la consulta:** el 1 con Pilar; el 2 con Elena y el 2 con Gustavo; el 4 con Darío; el 5 con Pilar; el 7 con Elena y el 7 con Gustavo. Siete.

**Punto por punto.**

1. **No se sostiene.** Las siete filas son de cinco accesos. Faltan el 3 y el 6, y se repiten el 2 y el 7. Es el mismo empate de la parte 4.
2. **La consulta no puede mostrar eso.** Un INNER JOIN saca justo los accesos cuya cuenta no figura. «Ninguna fila quedó sin persona» pasa siempre, haya o no cuentas desconocidas. Hay dos: `soporte` a las 09:40 y `prueba` a las 22:47.
3. **No se puede afirmar.** Hubo **un** acceso a las 23:10, con la cuenta `mesa`, que figura a nombre de dos personas. Pudo ser una, la otra o alguien más que tuviera la contraseña.
4. **La primera mitad es cierta para ese día y el resto no se sigue.** `archivo` no tiene accesos en esta tabla, que cubre un solo día. Además, el resultado del INNER JOIN no muestra ninguna cuenta sin accesos, así que ahí no se podía ver cuáles eran.

**La cuenta de control:** 7 con responsable + 2 sin responsable = 9, y los accesos son 7. Se pasa por dos, los dos accesos de `mesa`.

Acá está la diferencia con la parte 4. Allá la condición era mala y había una mejor, el número. Acá la condición es la que corresponde, y lo que no se cumple es la suposición: esta cuenta tiene dos responsables. No hay otra columna que diga quién fue. La repetición no es un defecto de la consulta: muestra una cuenta compartida.

**Las consultas que faltaban:**

```sql
SELECT a.id, a.hora, a.cuenta, r.persona
FROM accesos AS a
LEFT JOIN responsables AS r ON a.cuenta = r.cuenta;

SELECT a.id, a.hora, a.cuenta
FROM accesos AS a
LEFT JOIN responsables AS r ON a.cuenta = r.cuenta
WHERE r.cuenta IS NULL;

SELECT r.cuenta, r.persona
FROM responsables AS r
LEFT JOIN accesos AS a ON a.cuenta = r.cuenta
WHERE a.id IS NULL;
```

La primera da 9 filas; la segunda, 2 (los accesos 3 y 6); la tercera, 1 (`archivo`, Noemí).

**Qué averiguar afuera.** De quién son `soporte` y `prueba`, y si alguien las autorizó. Empezaría por el acceso 6: una cuenta sin responsable, a las 22:47, en el panel de unos hornos. Empezar por el 3 también se puede defender; lo que importa es dar la razón. Que una cuenta no esté en la lista no prueba un ataque: la lista puede estar desactualizada. También preguntaría quién usó `mesa` a las 23:10, y si `archivo` se usa otros días antes de tocarla.

> **Fuente:** los datos de la parte 1, de [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), de Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: respuestas propias. El resto es propio.
