# Trescientas mil pasadas

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio y las páginas de SQLite. Sirve para buscar cómo se escribe algo, no para que te den las predicciones hechas. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 130 minutos en cinco partes. Podés cortar al terminar cualquiera. El mejor corte es después de la parte 3.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, Python 3.9 o más nuevo, unos 100 MB libres y la carpeta del laboratorio. Si no la tenés, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/11-indices
bash preparar.sh
sqlite3 --version
```

`preparar.sh` arma `trabajo/pasadas.db`, la base del teleférico ficticio de las lecturas, con 300 000 pasadas inventadas. Siempre salen las mismas. La última orden dice si tenés la consola de SQLite.

**Si no tenés la consola**, no hace falta instalarla. Donde veas `sqlite3`, escribí `python3 pasadas.py sql` y dejá lo demás igual. Muestra lo mismo.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- En Windows, corré las órdenes en Git Bash, que viene con Git y trae `diff` y `sort`. Ahí Python puede llamarse `python` en lugar de `python3`.
- Si dice `no such table`, estás en otra carpeta o escribiste mal el nombre de la base: la consola crea una vacía sin avisar. Borrá ese archivo nuevo y volvé a la carpeta del laboratorio.
- Si dice que el índice ya existe (`already exists`), lo creaste antes: mirá con `sqlite3 trabajo/pasadas.db ".schema"` o, sin la consola, con `"SELECT sql FROM sqlite_master"`.
- Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `bash preparar.sh`. Si un script no encuentra `python3`, `python pasadas.py preparar` y `python pasadas.py comprobar` hacen lo mismo que los dos scripts.

## 1. Qué dice la documentación (20 min)

Abrí [Query Planning](https://www.sqlite.org/queryplanner.html), en inglés, y leé el §1, del 1.1 al 1.7. Los dibujos cuentan casi todo. Usa una tabla de frutas, estados y precios.

1. Anotá en qué apartado está cada idea y copiá las palabras en inglés que la sostienen:
   - a) Buscar por `rowid` no necesita recorrer la tabla.
   - b) Los índices no cambian la respuesta.
   - c) Con un índice de dos columnas, el de la primera sola sobra.
2. En la figura 12 se busca `Peach` con el índice de fruta y estado. ¿Qué hace con la columna del estado?
3. La página no trae el caso contrario: buscar por estado con ese índice y nada más. Dibujá los renglones del índice y explicá por qué no se puede ir al lugar.

Si la página no abre, o se terminan los 20 minutos, hacé lo que quede con las lecturas 1 y 2 y anotá qué quedó sin cotejar.

**Para retomar:** guardá las tres ideas con su apartado.

## 2. Predecir, antes del índice (25 min)

Mirá cómo es la tabla y tres filas:

```sh
sqlite3 trabajo/pasadas.db "SELECT sql FROM sqlite_master"
sqlite3 trabajo/pasadas.db "SELECT * FROM pasadas LIMIT 3"
```

`sqlite_master` es la tabla donde SQLite anota qué tablas e índices hay. `PRIMARY KEY`, la clave primaria, es la columna que identifica cada fila, sin repetidos. `NOT NULL` no admite que falte el valor. `LIMIT 3` corta después de tres filas. En la parte 4 vas a leer «en una sola transacción»: todas las filas se confirman juntas, de una vez.

Las cinco consultas están en `consultas.sql`:

| | Qué pregunta | Condición |
| --- | --- | --- |
| A | todas las pasadas de un pase | `pase = 'P15582'` |
| B | las de ese pase en julio | `pase = 'P15582' AND momento BETWEEN … AND …` |
| C | quién pasó durante tres minutos del 14 de julio | `momento BETWEEN … AND …` |
| D | la pasada número 150000 | `id = 150000` |
| E | cuántos rechazos hubo en el molinete M07 | `molinete = 'M07' AND resultado = 'rechazado'` |

`BETWEEN x AND y` pide lo que está entre los dos valores, con los extremos incluidos. `count(*)` cuenta filas en lugar de mostrarlas.

1. **Sin correr nada**, completá en `trabajo/respuestas.txt` las diez predicciones, `SCAN` o `SEARCH`: cinco para la base como está y cinco para cuando exista un índice sobre `(pase, momento)`. En papel, una razón para cada una.
2. Comprobá las primeras cinco. `planes.sql` tiene las mismas consultas con `EXPLAIN QUERY PLAN` delante:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db planes.sql
   ```

   Si alguna no coincide, no borres tu predicción del papel: anotá al lado qué te faltó mirar. En el archivo, corregila.
3. Guardá las filas y contá los pasos, las instrucciones que SQLite ejecuta por dentro:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db consultas.sql > trabajo/antes.txt
   python3 pasadas.py pasos trabajo/pasadas.db consultas.sql
   ```

   La consulta A devuelve 18 filas. ¿Cuántos pasos hizo por cada fila que devolvió? ¿Y D?

**Para retomar:** guardá `trabajo/respuestas.txt`, `trabajo/antes.txt` y la tabla de pasos.

## 3. Crear el índice y comparar (35 min)

1. Creá el índice. No corras `ANALYZE` ni crees otro:

   ```sh
   sqlite3 trabajo/pasadas.db "CREATE INDEX pasadas_pase_momento ON pasadas (pase, momento);"
   ```

2. Repetí `planes.sql` y compará con tus otras cinco predicciones. Compará la primera palabra, y mirá qué pone entre paréntesis en A y en B.
3. **Una consulta que no es D quedó igual que antes, aunque su columna está en el índice.** Explicá por qué con diez renglones inventados del índice, no con la regla. ¿Qué índice la haría buscar? No lo crees.
4. ¿Son las mismas filas? Escribí qué esperás y compará:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db consultas.sql > trabajo/despues.txt
   diff trabajo/antes.txt trabajo/despues.txt
   ```

   `diff` no muestra nada si dos archivos son iguales. Si muestra algo, `<` es de antes y `>` es de después. **Acá va a mostrar algo.** ¿Falta una fila? ¿Sobra? Mirá el `id`, el momento y el molinete de la que se movió.
5. Buscá una comparación que no dependa del orden y correla. Una forma: ordenar las líneas de cada archivo con `sort`, guardar cada resultado en otro archivo y comparar esos dos.
6. Contá los pasos otra vez. ¿En qué consultas cambiaron y en cuáles son exactamente los mismos?
7. `bash check.sh` revisa los diez planes, que el índice sea el pedido y que las filas sean las mismas. No revisa tus explicaciones.

**Para retomar:** guardá los planes, las dos comparaciones y los pasos de antes y de después.

## 4. Qué cuesta (20 min)

1. Predecí: si la tabla ocupa unos 13 MB y el índice repite dos de sus cinco columnas y el `id`, ¿cuánto va a ocupar todo junto? ¿Insertar va a tardar lo mismo, un poco más o varias veces más?
2. Medilo. Arma en una carpeta temporal la misma tabla sin el índice y con él, tres veces cada una:

   ```sh
   python3 pasadas.py costo
   ```

   Tarda menos de un minuto en una computadora común. Si se corta, correlo de nuevo: borra lo suyo.
3. ¿Las tres mediciones de cada fila se parecen? Si la diferencia entre «sin» y «con» no es más grande que la que hay entre las tres de una misma fila, cerrá otros programas y repetí.
4. El teleférico inserta unas 2 500 pasadas por día, de a una. Esta prueba insertó 300 000 de una vez. ¿Qué parte de tu resultado se puede llevar al caso real y qué parte no?

**Para retomar:** guardá la salida y tu respuesta al punto 4.

## 5. El banco de semillas (30 min)

**Sin ayuda**, y sin correr nada hasta el final. Caso ficticio.

Un banco de semillas guarda cada apertura de sus cámaras frías:

```sql
CREATE TABLE aperturas (
  id INTEGER PRIMARY KEY,
  momento TEXT NOT NULL,
  camara TEXT NOT NULL,
  tarjeta TEXT NOT NULL
)
```

Hay 60 000 filas de unos cuatro meses, 40 tarjetas y ningún índice. Entra una fila cada tres minutos. Dos preguntas se repiten:

- **P:** qué cámaras abrió una tarjeta en una quincena. La hace el personal de guardia muchas veces por día, con alguien esperando.
- **Q:** todas las aperturas de un día. La usa un informe que corre solo, una vez por mes, a la madrugada.

Hay lugar para **un solo índice**. Las tres propuestas:

> 1. `(momento, tarjeta)`. «Es la mejor: con ella, las dos preguntas dan SEARCH».
> 2. `(tarjeta, momento)`. «Q sigue dando SCAN, y no importa».
> 3. `(tarjeta)`. «Alcanza: después se filtra por fecha, y ocupa menos».

Entregá:

- para cada propuesta, qué plan esperás para P y para Q, y qué parte de la tabla o del índice hay que leer en cada caso;
- cuál elegís y por qué, y qué tiene de cierto la frase de las otras dos;
- qué dato del caso, si fuera otro, te haría elegir distinto;
- qué no podés saber con lo que hay acá.

Recién entonces armá la base con `python3 pasadas.py semillas`. Hacé una copia por propuesta, por ejemplo `cp trabajo/semillas.db trabajo/s1.db`, creá en cada una su índice y compará planes y pasos. Estas son P y Q:

```sql
SELECT id, momento, camara FROM aperturas WHERE tarjeta = 'T17' AND momento BETWEEN '2026-03-01 00:00:00' AND '2026-03-15 23:59:59';
SELECT id, momento, camara, tarjeta FROM aperturas WHERE momento BETWEEN '2026-03-09 00:00:00' AND '2026-03-09 23:59:59';
```

Para no escribirlas cada vez, guardalas en `trabajo/semillas.sql`. En `trabajo/planes-semillas.sql` poné las mismas dos, cada una con `EXPLAIN QUERY PLAN` delante. Después, en cada copia y con su índice ya creado:

```sh
python3 pasadas.py sql trabajo/s1.db trabajo/planes-semillas.sql
python3 pasadas.py pasos trabajo/s1.db trabajo/semillas.sql
```

**Para retomar:** guardá tu decisión antes de abrir la solución.

> **Fuente:** el §1 de [Query Planning](https://www.sqlite.org/queryplanner.html) y el §1.1 de [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Los casos, las consultas, las bases y el programa son propios.
