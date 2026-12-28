Recibís una planilla que repite datos y se contradice. La partís en tablas, hacés que la base rechace lo que rompe las reglas y escribís un programa corto que cambia dos cosas juntas o ninguna.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 6, la 7, la 8 y la 9. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases, la documentación de [SQLite](https://www.sqlite.org/lang.html), en inglés, y la del [módulo sqlite3 de Python](https://docs.python.org/es/3/library/sqlite3.html). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con SQLite 3.37 o más nuevo y Python 3.8 o más nuevo, como en la clase 9.
- **Qué trae el archivo.** `planilla.sql` crea una sola tabla, `planilla`, con los mismos diez renglones que ves en «El caso». No trae nada de la solución.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Un grupo pasea perros por el barrio. Cada renglón de su planilla dice que un perro fue a una salida:

| renglon | dia | turno | paseador | cel_paseador | plaza | chapa | perro | familia | cel_familia | a_favor |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 71 | Milo | Arce | 555-0211 | 4 |
| 2 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 72 | Nube | Arce | 555-0211 | 4 |
| 3 | 2027-08-02 | mañana | Julia | 555-0301 | Norte | 75 | Milo | Bordón | 555-0223 | 1 |
| 4 | 2027-08-02 | mañana | Omar | 555-0302 | Norte | 78 | Tango | Cueto | NULL | 2 |
| 5 | 2027-08-02 | tarde | Julia | 555-0301 | Río | 80 | Pampa | Dávila | 555-0247 | 0 |
| 6 | 2027-08-02 | tarde | Julia | 555-0301 | Río | 71 | Milo | Arce | 555-0211 | 4 |
| 7 | 2027-08-03 | mañana | Omar | 555-0302 | Norte | 75 | Milo | Bordón | 555-0223 | 1 |
| 8 | 2027-08-03 | mañana | Omar | 555-0302 | Norte | 80 | Pampa | Dávila | 555-0288 | 0 |
| 9 | 2027-08-03 | tarde | Julia | 555-0301 | Norte | 78 | Tango | Cueto | NULL | 2 |
| 10 | 2027-08-03 | tarde | Julia | 555-0301 | Norte | 72 | Nube | Arce | 555-0211 | 4 |

`a_favor` son los paseos ya pagos que le quedan **hoy** a esa familia. Los diez renglones ya están descontados.

Las reglas del grupo:

1. **Familias.** El nombre no se repite. Tienen un solo celular o ninguno, y dos familias pueden dar el mismo. Los paseos a favor son un número entero que nunca falta y nunca baja de 0.
2. **Perros.** Cada uno lleva una chapa con un número que no se repite y es de una sola familia. Dos perros pueden llamarse igual.
3. **Paseadores.** El nombre no se repite. Cada uno tiene un celular, y ese dato no puede faltar.
4. **Salidas.** Una salida es de un paseador, en un día y un turno, y va a una sola plaza. El turno es `mañana` o `tarde`. Un paseador no hace dos salidas en el mismo día y turno. Dos paseadores sí pueden salir a la vez, también a la misma plaza.
5. **Anotados.** Un perro se anota una sola vez en cada salida. Se anotan solo perros y salidas que existen.
6. **Lo único que puede faltar** es el celular de una familia.
7. **Anotar un perro en una salida gasta un paseo a favor de su familia.** Se hacen las dos cosas o ninguna.

Si dos renglones dan celulares distintos para la misma familia, vale el del día más nuevo.

Que un perro no esté en dos salidas a la vez lo cuida quien anota: la base no tiene que controlarlo.

## Preparar la planilla

Bajá [`planilla.sql`](planilla.sql) a una carpeta nueva, desde acá o desde «Archivos de trabajo». Abrí la terminal ahí:

```sh
sqlite3 paseos.db < planilla.sql
sqlite3 paseos.db
```

La segunda orden abre la consola. Si no tenés `sqlite3`, con Python 3.12 o más nuevo `python3 -m sqlite3 paseos.db` abre otra: pegá ahí el texto de `planilla.sql`. En Windows, donde dice `python3` probá con `py`. En PowerShell, donde `<` no funciona, la primera orden es `sqlite3 paseos.db ".read planilla.sql"`. Para empezar de nuevo, borrá `paseos.db`.

## Qué hay que hacer

**1. Las tablas.** Escribí `base.sql`: crea tus tablas y las llena a partir de `planilla`. Esa carga se hace una sola vez, con esta planilla. Cada dato queda en un solo lugar. Para cada tabla anotá su clave y qué regla la respalda. Tiene que haber dónde anotar a Vera, una paseadora nueva que todavía no salió, y a una familia que pagó paseos y todavía no trajo a su perro.

**2. Volver a la planilla.** Escribí una consulta que una tus tablas y devuelva las mismas columnas que `planilla`, sin `renglon`. Comparala con `planilla` en los dos sentidos y contá las filas. Explicá cada diferencia.

**3. Un cambio chico.** El celular de la familia Arce ahora es 555-0219. Mostrá qué filas vas a tocar, hacé el cambio y mostrá cuántas tocó. ¿En cuántas filas de la consulta de la parte 2 se ve?

**4. Lo que no entra y lo que sí.** Probá en una copia de la base. Para cada una de las reglas 1 a 6, al menos una fila que la rompa, con el error que dio. Y al menos cuatro filas válidas que a primera vista parecen malas, con la regla que las permite.

**5. Anotar entero o nada.** Escribí `anotar.py`: recibe el día, el turno, el paseador y la chapa, y hace los dos cambios de la regla 7. Si algo sale mal, no cambia nada y avisa. Probalo con estos seis casos, siempre a partir de la base como quedó al terminar la parte 1, y anotá cuántos anotados hay y cuántos paseos a favor tiene cada familia, antes y después:

| Caso | Pedido |
| --- | --- |
| a | Chapa 71, en la salida de Omar del 2027-08-03 a la mañana |
| b | Chapa 80, en la salida de Julia del 2027-08-03 a la tarde |
| c | Chapa 71, en la salida de Julia del 2027-08-02 a la mañana |
| d | Chapa 99, en la salida de Omar del 2027-08-03 a la mañana |
| e | Chapa 71, en una salida de Omar del 2027-08-09 a la mañana |
| f | Chapa 75, en la salida de Julia del 2027-08-02 a la tarde, y el programa se corta entre los dos cambios |

Si querés, empezá con estas líneas. Con `isolation_level=None`, Python no abre transacciones por su cuenta:

```python
import os, sqlite3, sys

dia, turno, paseador = sys.argv[1], sys.argv[2], sys.argv[3]
chapa = int(sys.argv[4])
con = sqlite3.connect("paseos.db", isolation_level=None)
```

El caso a se pide así: `python3 anotar.py 2027-08-03 mañana Omar 71`. Para el corte alcanza con `os._exit(9)` entre los dos cambios, solo en esa prueba.

## Qué entregás

Un solo texto con `base.sql`, la consulta de la parte 2, tus pruebas con lo que contestó la base, `anotar.py` y la tabla de los seis casos.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae una lista de filas para probar en tus tablas, los resultados de los seis casos, las fallas más comunes y una solución.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Primero tus tablas y las filas de prueba, después los seis casos de tu programa. Dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un dato en un solo lugar:** elegí uno, por ejemplo la plaza de una salida, y contá cuántas filas tendrías que corregir si cambia.
   - **Una fila mala o una buena:** corré el `INSERT` en una copia recién armada, con las claves foráneas activadas.
   - **Un caso de `anotar.py`:** corrélo en una copia y contá los anotados y los paseos a favor, antes y después.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste un caso de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cinco partes en un solo mensaje, sin datos personales.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, leer mal una restricción o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que una fila mala entra,** pedile el `INSERT` escrito para tus tablas y correlo en una copia, con las claves foráneas activadas.
- **Si dice que una fila buena no entra,** lo mismo. Buscá la regla que la permite.
- **Si dice que algo queda a medias,** pedile el pedido exacto. Corré `anotar.py` en una copia y contá antes y después.
- **Si propone otras tablas,** preguntale qué regla rompen las tuyas. Que haya otro diseño posible no es una falla.
- **Si dice «logrado»,** comprobá vos un caso, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés cuántas tablas hacen falta.** Tomá cada columna y preguntate qué hace falta conocer para que quede fijada. Las que contestan lo mismo van juntas. Volvé a la [lectura 2 de la clase 7](../../clases/07-disenar-tablas/lectura-2.md).
- **Al llenar una tabla sale `UNIQUE constraint failed`.** Hay dos filas para lo mismo, y se contradicen. Miralas y usá la regla de los celulares.
- **Al unir salen filas de más o de menos.** Volvé a la [lectura 3 de la clase 7](../../clases/07-disenar-tablas/lectura-3.md).
- **Una fila mala entra.** Mirá qué deja pasar la restricción que pusiste, sobre todo si falta el dato o no es un número. Volvé a la [lectura 2 de la clase 8](../../clases/08-restricciones/lectura-2.md). Si es una clave foránea, a la [lectura 3](../../clases/08-restricciones/lectura-3.md).
- **`foreign key mismatch`.** La clave foránea apunta a columnas que no son clave ni `UNIQUE` del otro lado, o le falta alguna.
- **El programa avisa el error y algo quedó guardado.** Buscá qué instrucción corre después del aviso. Volvé a la [lectura 3 de la clase 9](../../clases/09-transacciones/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, los datos y las reglas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
