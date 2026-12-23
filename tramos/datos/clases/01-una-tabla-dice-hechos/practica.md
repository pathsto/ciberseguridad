# Qué distingue a un préstamo de otro

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el libro que se enlaza y la documentación de SQLite. Sirve para entender una palabra o un comando, no para que te den la respuesta. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Primero se trabaja en papel; la base entra después.

**Qué hace falta.** Para las partes 1, 2 y 5, papel. Para la 3, SQLite 3.37 o más nuevo; para la 4, además, Bash y Python 3. macOS ya trae SQLite. En Debian o Ubuntu se instala con `sudo apt install sqlite3`. Para Windows hay un programa en la [página de descargas de SQLite](https://www.sqlite.org/download.html), o podés usar la máquina virtual de Arquitectura. Si no podés instalarlo, la parte 3 trae las salidas guardadas y la 4, una ronda impresa.

Son 115 minutos en cinco partes. Podés cortar al final de cualquiera y seguir otro día.

**La planilla.** Caso ficticio. Una biblioteca de herramientas presta gubias, prensas y cepillos a luthiers, las personas que hacen y reparan instrumentos de cuerda. Cada renglón es un préstamo:

| recibo | socio | herramienta | salida | vence |
| --- | --- | --- | --- | --- |
| 201 | Ema | gubia-2 | 2026-03-03 | 2026-03-10 |
| 202 | Ema | prensa-1 | 2026-03-03 | 2026-03-10 |
| 203 | Bruno | cepillo-1 | 2026-03-03 | 2026-03-10 |
| 204 | Dalia | gubia-2 | 2026-03-11 | 2026-03-18 |
| 205 | Ema | cepillo-1 | 2026-03-11 | 2026-03-18 |
| 206 | Bruno | prensa-1 | 2026-03-12 | 2026-03-19 |
| 207 | Ema | gubia-2 | 2026-03-20 | 2026-03-27 |
| 208 | Dalia | formon-1 | 2026-03-20 | 2026-03-27 |

`salida` es el día en que se llevó la herramienta y `vence`, el último día para devolverla.

## 1. Las palabras del libro (20 min)

1. En [Database Design, capítulo 7](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.07%3A_The_Relational_Data_Model), en inglés, leé «Column», «Domain» y «Records», y las dos primeras líneas de «Properties of a Table». Podés saltear la fórmula de «Relation».
2. Escribí con tus palabras qué son *row*, *column* y *domain*, y al lado de cada una, un ejemplo de la planilla de préstamos.
3. Para `herramienta`, `salida` y `vence`, escribí el dominio y un valor que sea del tipo correcto (un texto) y que igual esté fuera del dominio.
4. El libro dice que en una tabla no hay filas repetidas. ¿Qué viste que hace SQLite si nadie le da una clave? Anotá la diferencia.

Si la página no abre, hacé los puntos 2 a 4 con la primera lectura y anotá que no pudiste cotejar con el libro.

**Para retomar:** guardá tus tres definiciones.

## 2. En papel (25 min)

1. Escribí la oración con huecos que se lee en cada fila. Después escribí completas las de los recibos 201, 204 y 207.
2. Anotá dos cosas que alguien podría querer saber sobre esos préstamos y que ninguna fila dice.
3. Seis personas proponen seis claves. Para cada una, buscá dos filas que la descarten. Si no las encontrás después de mirar todas, escribí «ninguno».

| Clave propuesta | Dos recibos que la descartan | Cuántas filas entrarían |
| --- | --- | --- |
| `socio` | | |
| `herramienta` | | |
| (socio, salida) | | |
| (socio, herramienta) | | |
| (herramienta, salida) | | |
| `recibo` | | |

4. Completá la última columna: de cada valor de la clave entra la primera fila que lo trae, en el orden de la planilla.
5. Sin mirar las filas, contestá: ¿se puede repetir (socio, herramienta, salida)? ¿Por qué lo sabés?

**Para retomar:** guardá la tabla. Es tu predicción para la parte 3.

## 3. Que lo diga la base (25 min)

1. Descargá el material con `git clone https://github.com/pathsto/ciberseguridad.git`, si todavía no lo tenés. Desde la carpeta `ciberseguridad`:

   ```sh
   cd tramos/datos/labs/01-claves
   bash preparar.sh
   sqlite3 --version
   ```

   `preparar.sh` necesita Bash y Python 3. Si te falta alguno, creá la carpeta y copiá la planilla a mano; alcanza para toda esta parte:

   ```sh
   mkdir trabajo
   cp prestamos.sql trabajo/
   ```

2. Abrí `trabajo/prestamos.sql` con un editor de texto. Buscá la línea `PRIMARY KEY (socio)`: es la única que vas a cambiar. Las ocho filas ya están escritas.
3. Cargá la planilla con esa primera clave:

   ```sh
   sqlite3 :memory: < trabajo/prestamos.sql
   ```

   `:memory:` pide una base que vive en la memoria y desaparece al terminar. Así, cada vez empezás de cero y no hay nada que borrar. En PowerShell se escribe `sqlite3 :memory: ".read trabajo/prestamos.sql"`.

4. Para cada aviso, buscá en el archivo la línea que nombra y anotá el recibo. Después anotá el número de «filas que entraron».
5. Cambiá lo que está entre paréntesis por la clave siguiente, sin acentos y con coma si son dos columnas: `PRIMARY KEY (socio, salida)`. Guardá y volvé a cargar. Repetí hasta probar las seis.
6. Compará con tu tabla. Si algo no coincide, encontrá primero **qué fila miraste mal** y recién después corregí.
7. (socio, salida) y (socio, herramienta) dejan entrar la misma cantidad. ¿Son igual de malas por la misma razón? Decí qué préstamo se pierde con cada una.

**Si algo falla:**

- `no such table: prestamos`: la tabla no se creó. Mirá el primer aviso, más arriba: suele ser un paréntesis, una coma o el nombre de una columna.
- Un aviso que nombra `STRICT`: tu SQLite es anterior a la 3.37. Borrá esa palabra y dejá `);`. Las claves se comportan igual en esta práctica.
- `trabajo` ya existe: tenés una práctica empezada. Seguí con esa, o cambiale el nombre a la carpeta.

**Sin SQLite:** compará con el **listado A**, del final. Son las salidas reales de las seis cargas.

**Para retomar:** guardá la tabla con lo que predijiste y lo que pasó.

## 4. Una ronda nueva (20 min)

`preparar.sh` armó también `trabajo/ronda.sql`, con nueve préstamos sorteados. Los tuyos son distintos de los de otra persona.

1. Leé las filas y, **sin cargarlas**, completá `trabajo/respuestas.txt`: para cinco claves, cuántas filas entran y dos recibos que la descartan, o `ninguno`.
2. Anotá en qué clave tenés más dudas, y por qué.
3. Corré `bash check.sh`. Dice qué no coincide, pero no la respuesta.
4. Cargá la ronda con una de las claves que marcaste `ninguno`, o con la que más dudas te dio, y compará.

El verificador compara tus respuestas con esas nueve filas. No sabe si una clave es buena: eso es la parte 5.

**Sin Python:** resolvé el **listado B** en papel. Los resultados están en la solución: no la abras antes de guardar los tuyos.

**Para retomar:** guardá `respuestas.txt`.

## 5. Las reglas (25 min)

Sin ayuda: ni textos ni documentación. La consola de SQLite sí.

Conseguiste las reglas de la biblioteca:

> - Cada herramienta tiene su etiqueta: `gubia-1` y `gubia-2` son dos gubias distintas.
> - En el registro no hay dos socios con el mismo nombre.
> - Una persona puede llevarse varias herramientas el mismo día.
> - La herramienta que vuelve se puede prestar otra vez el mismo día, a quien la pida, también a quien la devolvió.
> - Cada préstamo de una herramienta usa el recibo siguiente de un solo talonario. Los talonarios vienen numerados de fábrica y cada uno sigue donde terminó el anterior.

1. Dos claves de la parte 2 quedaron sin descartar. Para cada una, escribí qué regla la respalda o qué caso permitido la rompe.
2. Agregá a `trabajo/prestamos.sql`, antes de los `SELECT`, los recibos 209 y 210: dos préstamos que las reglas permitan, elegidos para que una de esas dos claves rechace el segundo. Predecí qué pasa con cada clave y cargá el archivo con las dos.
3. Ahora agregá el recibo 211, con los mismos datos que el 210 en las otras cuatro columnas. Con la clave `recibo`, ¿qué hace la base? ¿Es el mismo préstamo anotado dos veces o son dos préstamos? ¿Quién lo puede saber?
4. **Un caso nuevo**, también ficticio. Un grupo de astronomía presta sus dos telescopios. Estas son las reservas de abril, que van a seguir en la misma tabla con las de los meses que vienen:

| id | persona | telescopio | noche |
| --- | --- | --- | --- |
| 1 | Nadia | norte | 2026-04-10 |
| 2 | Nadia | norte | 2026-04-11 |
| 3 | Ciro | norte | 2026-04-12 |
| 4 | Nadia | sur | 2026-04-12 |
| 5 | Ciro | sur | 2026-04-13 |
| 6 | Tobías | sur | 2026-04-14 |

Ciro escribió: «La clave es `id`. Está para eso, no se repite en ninguna fila y es un número». Las reglas del grupo:

> - Cada telescopio tiene su propio talonario de reservas, que empezó en el 1 y nunca repite un número.
> - Cada noche, cada telescopio se reserva para una sola persona. Si alguien cancela, se borra la fila.
> - Una persona puede reservar los dos telescopios la misma noche, para comparar.

Entregá tu dictamen sobre lo que escribió Ciro, la clave que usarías vos con la regla que la respalda, una fila que las reglas permitan y la clave de Ciro rechace, y una que las reglas prohíban y la tuya rechace. Hay más de una clave con una regla que la respalda: elegí una y mostrá también una fila que las reglas prohíban y que tu clave dejaría entrar.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Listados

**Listado A.** Salidas reales de SQLite 3.51.0 con cada clave de la parte 3. No están las filas que muestra `SELECT * FROM prestamos`; quedan los avisos y la cuenta. La línea 11 del archivo es la del recibo 201, la 12, la del 202, y así hasta la 18, la del 208.

```text
PRIMARY KEY (socio)
Runtime error near line 12: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 15: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 16: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 17: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 18: UNIQUE constraint failed: prestamos.socio (19)
filas que entraron|3

PRIMARY KEY (herramienta)
Runtime error near line 14: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 15: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 16: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 17: UNIQUE constraint failed: prestamos.herramienta (19)
filas que entraron|4

PRIMARY KEY (socio, salida)
Runtime error near line 12: UNIQUE constraint failed: prestamos.socio, prestamos.salida (19)
filas que entraron|7

PRIMARY KEY (socio, herramienta)
Runtime error near line 17: UNIQUE constraint failed: prestamos.socio, prestamos.herramienta (19)
filas que entraron|7

PRIMARY KEY (herramienta, salida)
filas que entraron|8

PRIMARY KEY (recibo)
filas que entraron|8
```

**Listado B.** Ronda impresa. Es la que arma `bash preparar.sh 1`.

| recibo | socio | herramienta | salida | vence |
| --- | --- | --- | --- | --- |
| 840 | Hugo | cuchilla-1 | 2026-04-01 | 2026-04-08 |
| 841 | Hugo | prensa-2 | 2026-04-04 | 2026-04-11 |
| 842 | Hugo | cuchilla-1 | 2026-04-04 | 2026-04-11 |
| 843 | Vera | cuchilla-1 | 2026-04-05 | 2026-04-12 |
| 844 | Hugo | prensa-2 | 2026-04-05 | 2026-04-12 |
| 845 | Nilda | lima-4 | 2026-04-05 | 2026-04-12 |
| 846 | Hugo | prensa-2 | 2026-04-08 | 2026-04-15 |
| 847 | Ciro | lima-4 | 2026-04-09 | 2026-04-16 |
| 848 | Vera | cuchilla-1 | 2026-04-12 | 2026-04-19 |

Las cinco claves: `socio`, `herramienta`, (socio, salida), (socio, herramienta) y (herramienta, salida).

> **Fuente:** la lectura de la parte 1 es de [Database Design, 2.ª edición](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)), de Adrienne Watt, en inglés, con licencia CC BY (la página no dice la versión). Los comandos salen de [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), en el dominio público. Las consignas, las planillas y los casos son propios.
