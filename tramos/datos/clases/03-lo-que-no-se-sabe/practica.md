# Tres consultas que suman el total

**Ayuda permitida: documentación** en las partes 1 a 3: los textos de la clase, el `README.md` del laboratorio y la página de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den la consulta hecha. En la parte 4, **sin ayuda**. Todo es gratis y sin cuenta.

Son 147 minutos en cuatro partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo, la consola de SQLite y la carpeta del laboratorio. macOS suele traer la consola. En Debian se instala con `sudo apt install sqlite3`. En Windows, usá tu máquina virtual Linux. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/03-lo-que-no-se-sabe
bash preparar.sh
sqlite3 -readonly trabajo/ejemplo.db
```

La última orden abre la consola con la tabla de las lecturas. `-readonly` hace que no puedas cambiar los datos sin querer. Cada vez que abras la consola, escribí primero estas dos líneas:

```text
.mode column
.nullvalue -null-
```

Las órdenes que empiezan con punto son de la consola y van sin punto y coma. Las consultas **terminan con punto y coma**. Probá con `SELECT * FROM mediciones;` y compará con la lectura 1. Según la versión, los números pueden salir alineados a la derecha y puede cambiar el `sqlite>` que aparece antes de cada línea. `.quit` cierra la consola.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si aparece `...>`, a la consulta le falta el punto y coma. Escribilo y apretá Enter. Si sigue apareciendo, falta cerrar una comilla: escribí `';`, apretá Enter y empezá la consulta de nuevo.
- Si dice `unable to open database`, no estás en la carpeta del laboratorio o falta `bash preparar.sh`.
- Si dice `no such table`, abriste otra base. Salí con `.quit` y revisá el nombre.
- Si dice `no such column`, revisá el nombre de la columna y que los textos estén entre comillas simples, como `'Vera'`.
- Si no podés instalar la consola y tenés Python 3.12 o más nuevo, cada consulta se puede correr así: `python3 -m sqlite3 trabajo/ejemplo.db "SELECT * FROM mediciones;"`. Muestra `None` donde la consola muestra `-null-`.
- Si `preparar.sh` dice que ya hay una carpeta `trabajo/`, cambiale el nombre: ahí están tus consultas.

## 1. La fuente y la tabla de verdad (30 min)

Leé [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), de Software Carpentry, en inglés, completa. Es una página. Usa otra base, con mediciones de una expedición: no hace falta bajarla.

1. Para cada idea, copiá las palabras en inglés que la sostienen o que la contradicen. **Dos de las cinco no se sostienen:**
   - a) `WHERE` se queda solo con las filas donde la condición es verdadera.
   - b) `dated != NULL` trae las filas que tienen fecha (`!=` es otra manera de escribir `<>`).
   - c) Las funciones que combinan varios valores, como el promedio, dejan afuera los NULL.
   - d) NULL es otra forma de escribir un texto vacío.
   - e) Que las filas dudosas entren o no en el resultado hay que decidirlo en cada caso.
2. **A mano**, completá esta tabla con V, F o D (desconocido). Usá el método de la lectura 2: probá con los dos valores.

   | A | B | A `AND` B | A `OR` B |
   | --- | --- | --- | --- |
   | V | V | | |
   | V | F | | |
   | V | D | | |
   | F | V | | |
   | F | F | | |
   | F | D | | |
   | D | V | | |
   | D | F | | |
   | D | D | | |

   Y aparte, `NOT` V, `NOT` F y `NOT` D.
3. Comprobala en la consola. V es `1`, F es `0` y D es `NULL`. Por ejemplo, `SELECT 1 AND NULL, 0 AND NULL, NULL AND NULL;` da tres casillas juntas. Si una no coincide, escribí qué diste por sabido.

Si la página no abre, buscá las cinco ideas en las lecturas y anotá qué quedó sin cotejar.

**Para retomar:** guardá la tabla de verdad. La vas a usar en la parte 3.

## 2. Aprobó Vera, aprobó otra persona, no se sabe (40 min)

Caso ficticio. El mariposario revisa quién puede entrar a cada lugar. Cada fila de `accesos` es un permiso ya dado, y `aprobo` dice quién lo aprobó, cuando alguien lo anotó:

```text
id  persona  lugar       aprobo
--  -------  ----------  ------
1   Bruno    incubadora  Vera
2   Carla    depósito    Nico
3   Dante    incubadora  -null-
4   Elsa     jardín      Vera
5   Bruno    oficina     Olga
6   Farid    depósito    Vera
7   Carla    incubadora  -null-
8   Gina     jardín      Nico
9   Dante    oficina     Vera
10  Elsa     oficina     -null-
11  Farid    jardín      Olga
12  Gina     incubadora  Vera
13  Hugo     jardín      -null-
14  Hugo     incubadora  Nico
15  Irma     depósito    Olga
```

1. **En papel**, repartí los quince números de `id` en tres grupos: aprobó Vera, aprobó otra persona, no se sabe. Contá cada grupo.
2. Escribí las tres consultas en `trabajo/vera.sql`, `trabajo/otra.sql` y `trabajo/no-se-sabe.sql`, con cualquier editor de texto. Tienen que mostrar la columna `id`. La línea que ya trae cada archivo empieza con `--`: es un comentario y la base no lo lee.
3. Abrí la base con `sqlite3 -readonly trabajo/accesos.db`, escribí las dos líneas de siempre y corré cada archivo con `.read trabajo/vera.sql`. **Contá las filas que salen**, a mano: contar con SQL viene más adelante.
4. Hacé la cuenta de control: las tres cantidades tienen que sumar 15. Compará también los números de `id` con tu papel. Que la suma dé no alcanza.
5. Salí de la consola con `.quit` y corré `bash check.sh tres`. Prueba tus consultas con esta base y con otras armadas al azar. Dice cuántas filas faltan o sobran, no cuáles.
6. Ahora un pedido con dos partes: **los accesos a la incubadora donde no consta que los aprobó Vera**. Marcalos primero en papel. Escribí la consulta en `trabajo/revisar.sql`, comparala con tu papel y corré `bash check.sh revisar`.

Si una consulta da mal, no la cambies al azar. Elegí una fila que falta o que sobra y mirá qué da tu condición en esa fila, como en la lectura 1.

**Para retomar:** guardá las cuatro consultas, sus cuentas y la primera versión de las que corregiste.

## 3. La consulta que no trae a nadie (47 min)

La tabla `equipo` tiene a las cinco personas que pueden aprobar un acceso: Vera, Nico, Olga, Ramiro y Delfina. Alguien quiso saber quiénes de ellas no figuran en ninguna fila de `accesos` como quien aprobó. `trabajo/sin-aprobar.sql` tiene su consulta:

```sql
SELECT nombre
FROM equipo
WHERE nombre NOT IN (SELECT aprobo FROM accesos);
```

Lo que va entre paréntesis es otra consulta. La base la resuelve y usa la columna que devuelve como lista.

1. Mirá el listado de la parte 2 y escribí quiénes tendrían que salir.
2. Corré la consulta. ¿Qué diría de ella alguien que solo mira la pantalla?
3. Corré sola la consulta de adentro, `SELECT aprobo FROM accesos;`, y leé la lista completa.
4. Elegí una persona que debería salir y una que no. Escribí, con tu tabla de verdad, qué da la condición para cada una. Comprobalo poniendo la condición como columna.
5. Corregí la consulta en `trabajo/sin-aprobar.sql` y corré `bash check.sh sin-aprobar`.
6. Escribí en una oración qué podés afirmar de las personas que salen. Después buscá en `accesos` las filas que te impiden decir «nunca aprobaron un acceso».

Si a los 15 minutos no encontraste la causa, volvé a la sección «Un NULL adentro de la lista» de la lectura 3 y repetí el punto 3.

**Que la base no deje entrar la fila.** Hasta acá buscaste filas dudosas que ya estaban. Una **regla** de la tabla rechaza la fila antes de guardarla. Acá vas a usar dos, en papel:

- `UNIQUE (a, b)`: no puede haber dos filas con los mismos valores en **todas** esas columnas a la vez.
- `CHECK (condición)`: rechaza la fila si la condición da **falso**. Si da NULL, la deja pasar. Es al revés que `WHERE`, que solo trae lo verdadero.

Caso ficticio resuelto. Un club de lectura presta libros:

| id | ejemplar | persona | salida | modo | sena |
| --- | --- | --- | --- | --- | --- |
| 1 | L-12 | Pía | 2026-05-04 | gratis | NULL |
| 2 | L-12 | Teo | 2026-06-01 | con seña | 800 |
| 3 | L-30 | Pía | 2026-06-01 | con seña | NULL |
| 4 | L-08 | Ema | 2026-06-08 | gratis | NULL |
| 5 | L-08 | Teo | 2026-06-08 | gratis | NULL |

**Pedido 1: un ejemplar sale una sola vez por día.** Para juzgar una regla, buscá una fila que tenga que entrar y otra que no, y probá las dos.

| Regla | Qué hace |
| --- | --- |
| `UNIQUE (ejemplar, persona, salida)` | **Deja pasar de más.** Las filas 4 y 5 entran, porque cambia la persona |
| `UNIQUE (ejemplar)` | **Frena de más.** Rechaza la fila 2, que es otro día |
| `UNIQUE (ejemplar, salida)` | Cumple. Acepta L-12 el 15 de junio y rechaza otro L-12 el 1 de junio |

Van las columnas que nombra el pedido, ni una más ni una menos. Queda un hueco: dos filas de L-12 **sin fecha** entran las dos, porque un NULL no es igual a otro. Si la fecha es obligatoria, se agrega `NOT NULL` a la columna.

**Pedido 2: con seña, lleva un importe mayor que cero; gratis, no lleva importe.** `CHECK (sena > 0)` deja pasar la fila 3: `NULL > 0` da NULL. También deja pasar un préstamo gratis con 300 de seña. Se escribe un caso por cada modo, y se dice qué pasa con el NULL:

```sql
CHECK (
  (modo = 'gratis' AND sena IS NULL)
  OR (modo = 'con seña' AND sena IS NOT NULL AND sena > 0)
)
```

Acepta la 1 y la 2, y rechaza la 3. Si `modo` pudiera ser NULL, la condición volvería a dar NULL: esa columna también lleva `NOT NULL`.

**Pedido 3: entre todas sus señas, nadie puede tener más de 5000.** No se puede escribir así. Un `CHECK` mira la fila que entra, y acá hay que sumar otras. Lo cuida el programa antes de guardar, y una consulta que sume por persona muestra si alguien se pasó. Esa consulta la escribís en la clase 5.

**Antes de agregar la regla, mirá lo que ya está.** Si una fila guardada no la cumple, la base no agrega la regla.

- **Las filas 4 y 5 chocan.** Una sobra, y la tabla no dice cuál. Se busca afuera, por ejemplo en la ficha de papel firmada. Si por la que sobra se anotó algo en otra tabla, como un cobro en la caja, se corrige también. Los dos cambios van juntos: o se guardan los dos, o ninguno.
- **La fila 3 no tiene importe.** Se le pregunta a quien cobró. Poner 800 para que entre es inventar un dato.

**Y aunque esté la regla,** nadie controla que la fecha o el importe sean ciertos: solo que tengan la forma pedida.

**Probalo, en papel.** Caso ficticio. Un centro cultural anota los encuentros de sus grupos. `grupo`, `fecha`, `turno` y `tipo` son `NOT NULL`:

| id | grupo | fecha | turno | tipo | invitado |
| --- | --- | --- | --- | --- | --- |
| 1 | Ancla | 2026-07-03 | mañana | abierto | NULL |
| 2 | Ancla | 2026-07-03 | tarde | con invitado | Nora Paz |
| 3 | Brújula | 2026-07-04 | tarde | con invitado | NULL |
| 4 | Brújula | 2026-07-10 | mañana | abierto | NULL |
| 5 | Brújula | 2026-07-10 | mañana | abierto | NULL |

7. Piden que un grupo no tenga dos encuentros en el mismo turno del mismo día. Alguien propone `UNIQUE (grupo, fecha)`. ¿Qué fila legítima frena? Escribí la regla que cumple, con una fila nueva que acepta y otra que rechaza.
8. Piden que «con invitado» lleve un nombre y «abierto» no lleve ninguno. Alguien propone `CHECK (invitado <> '')`, donde `''` es un texto vacío. Escribí dos filas que deja pasar y no debería. Después escribí la regla que cumple, con una fila que acepta y otra que rechaza.
9. Piden que cada grupo se reúna por lo menos una vez por mes. ¿Por qué no sale con un `CHECK`? ¿Quién lo cuida?
10. ¿Qué filas de la tabla impiden agregar tus dos reglas? ¿Qué averiguás antes de tocarlas, y a quién le preguntás?

**Para retomar:** guardá la consulta corregida, tu oración y tus reglas.

## 4. Las llaves del taller (30 min)

**Sin ayuda** y sin volver a las lecturas. `check.sh` no revisa esta parte: la comprobás vos.

Caso ficticio. Un taller de luthería compartido anota quién autorizó cada llave. Hasta el año pasado se anotaba en la base. Ahora se carga con un formulario. Los datos están en `trabajo/taller.db`: la tabla `llaves` tiene 12 filas, con `id`, `persona`, `lugar` y `autorizo`, y la tabla `responsables` tiene, en `nombre`, a las cuatro personas que pueden autorizar una llave. Quien revisó las llaves dejó este informe:

> 1. Iris autorizó 4 llaves (`autorizo = 'Iris'`).
> 2. Otra persona autorizó 5 (`autorizo <> 'Iris'`).
> 3. De 3 no se sabe quién las autorizó (`autorizo IS NULL`).
> 4. 4 + 5 + 3 = 12. La suma da el total, así que cada llave está en el grupo que le corresponde.
> 5. Busqué responsables que no figuren en ninguna llave, con `NOT IN`, y no salió nadie. Los cuatro autorizaron alguna.
> 6. Propongo completar las 3 que faltan con «Iris», que es quien más llaves autoriza. Así el listado queda cerrado.

Entregá:

- un dictamen de cada punto: qué sostienen los datos y qué no, con la consulta que lo muestra y las filas enteras que trae;
- las consultas corregidas, sus cuentas y tu cuenta de control;
- por qué la suma del informe no avisó nada;
- qué harías con las llaves donde no se sabe quién autorizó, y qué se pierde si se hace lo que propone el punto 6;
- algo que no podés saber con lo que hay en esta base.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la lectura de la parte 1 es [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los casos, las tablas, el informe y los programas son propios.
