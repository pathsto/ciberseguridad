# Solución: trescientas mil pasadas

Comparala con lo tuyo después de escribirlo. Las salidas son de una corrida con SQLite 3.53.4. Tus planes pueden tener otro texto después de SCAN o SEARCH, y tus pasos y tiempos van a ser otros. Lo que tiene que coincidir son las palabras SCAN y SEARCH, las filas y qué consultas cambian.

## 1. Qué dice la documentación

| Idea | Dónde | Palabras del texto |
| --- | --- | --- |
| a | §1.2 | «SQLite can find the correct row using a binary search» |
| b | §1.5 | «indices should never change the answer» |
| c | §1.6 | «if we have Idx3, we do not really need Idx1 any more» |

**Punto 2.** La ignora: «by simply ignoring the "state" column of Idx3». Los renglones de `Peach` están juntos, y el estado solo los ordena entre ellos.

**Punto 3.** En ese índice los estados quedan repartidos: cada fruta empieza de nuevo con los suyos. Un renglón de `CA` puede estar al lado de cualquier fruta, así que hay que mirarlos todos.

## 2 y 3. Los planes

| | Antes | Después | Por qué |
| --- | --- | --- | --- |
| A | SCAN | SEARCH, `(pase=?)` | el pase es la primera columna del índice |
| B | SCAN | SEARCH, `(pase=? AND momento>? AND momento<?)` | usa las dos: el pase fijo y un rango de momentos |
| C | SCAN | **SCAN** | el momento solo está ordenado dentro de cada pase |
| D | **SEARCH** | SEARCH | la tabla ya está ordenada por `id` |
| E | SCAN | SCAN | ni el molinete ni el resultado están en el índice |

Los errores más comunes son dos: poner SCAN en D porque «todavía no hay índices», y poner SEARCH en C porque «el momento está en el índice».

**La que quedó afuera es C.** Por ejemplo, estos renglones del índice, en su orden:

```text
P00001  2026-06-03 10:15:00
P00001  2026-07-14 10:01:10   <-
P00001  2026-09-20 16:40:00
P00002  2026-06-11 09:30:00
P00002  2026-08-02 12:00:00
P00003  2026-07-14 10:02:40   <-
P00003  2026-07-30 15:20:00
P00004  2026-06-01 11:11:00
P00005  2026-07-14 09:59:00
P00005  2026-07-14 10:00:30   <-
```

Las marcadas son las de los tres minutos. Hay una con P00001, otra con P00003 y otra con P00005, y podría haber una con cualquiera de los 20 000 pases. No hay un lugar adonde ir. La haría buscar un índice que **empiece** por `momento`.

E también quedó igual, por otra razón: sus columnas no están en el índice.

**¿Son las mismas filas?** `diff` muestra esto:

```text
4d3
< 75196|2026-07-01 09:49:45|M05|paso
5a5
> 75196|2026-07-01 09:49:45|M05|paso
19d18
< 75196|2026-07-01 09:49:45|M05|paso
20a20
> 75196|2026-07-01 09:49:45|M05|paso
```

Es la misma fila, que cambió de lugar: una vez en A y otra en B. Su vecina es `77281|2026-07-01 09:11:20|M12|paso`. El M12 estaba sin red y mandó sus pasadas al cierre, así que esa fila tiene un `id` más alto y una hora más temprana. Sin el índice salen por `id`; con él, por momento.

Comparadas sin depender del orden, no hay diferencias:

```sh
sort trabajo/antes.txt > trabajo/antes-ordenado.txt
sort trabajo/despues.txt > trabajo/despues-ordenado.txt
diff trabajo/antes-ordenado.txt trabajo/despues-ordenado.txt
```

También sirve agregar `ORDER BY momento, id` a las consultas y repetir las dos corridas. No alcanza con contar las líneas: puede faltar una y sobrar otra.

**Los pasos:**

| | Filas | Antes | Después |
| --- | --- | --- | --- |
| A | 18 | 900 112 | 174 |
| B | 5 | 900 087 | 54 |
| C | 12 | 1 092 293 | 1 092 293 |
| D | 1 | 12 | 12 |
| E | 1 | 950 975 | 950 975 |

En A son unos 50 000 pasos por fila devuelta antes, y unos 10 después. C, D y E dan lo mismo: su plan no cambió.

**Qué demuestra.** Que en esta base, con esta versión de SQLite, A y B leen mucho menos y las cinco devuelven las mismas filas. **Qué no.** Que cualquier otra consulta mejore, ni que otra versión elija el mismo camino.

## 4. Qué cuesta

```text
300000 filas, en una sola transacción, tres veces cada una
                   espacio      insertar (s): las tres    la del medio
sin índice         13.4 MB            0.16  0.16  0.14            0.16
con índice         25.1 MB            0.70  0.76  0.67            0.70
```

- **Espacio.** El índice suma casi otra tabla: los pases y los momentos son buena parte de lo que se guarda, y cada renglón repite además el `id`.
- **Tiempo.** Acá, insertar tardó más de cuatro veces más. Las tres mediciones de cada fila se parecen entre sí mucho más que las dos filas entre ellas, así que la diferencia no es ruido.
- **Punto 4.** El **espacio** se puede llevar al caso real, con 300 000 filas parecidas. Que cada pasada escriba también en el índice, también. La **proporción de tiempo** no: de a una, cada inserción confirma sus cambios en el disco, y ese trabajo, que está con índice o sin él, puede pesar más que el índice. Con 2 500 pasadas en nueve horas, una cada trece segundos, es muy probable que nadie lo note, y habría que medirlo así para afirmarlo.

## 5. El banco de semillas

| Propuesta | P | Pasos de P | Q | Pasos de Q |
| --- | --- | --- | --- | --- |
| sin índice | SCAN | 184 398 | SCAN | 210 259 |
| 1. `(momento, tarjeta)` | SEARCH | 36 826 | SEARCH | 3 843 |
| 2. `(tarjeta, momento)` | SEARCH | **1 267** | SCAN | 210 259 |
| 3. `(tarjeta)` | SEARCH | 8 781 | SCAN | 210 259 |

**Conviene la 2.** P es la que se hace muchas veces por día y con alguien esperando. Con la tarjeta primero y el momento después, se leen solo los 176 renglones que se devuelven.

- **La 1** dice algo cierto: las dos dan SEARCH. Pero para P va al 1 de marzo y lee las 7 217 aperturas de la quincena, de las 40 tarjetas, para quedarse con 176. SEARCH dice cómo se llega, no cuánto se lee. Mejora mucho a Q, que nadie espera.
- **La 3** también acierta en que ocupa menos y en que para P busca. Lee las 1 458 aperturas de la tarjeta en los cuatro meses, va a la tabla por cada una y descarta casi todas. Y empeora sola: cuanto más historia haya, más descarta.
- **Qué me haría cambiar.** Si Q se pidiera todo el día con alguien esperando, o si P preguntara por una quincena de **todas** las tarjetas, convendría la 1. Si se pudieran tener dos índices, con una fila cada tres minutos el costo de escribir es bajo: la 2 y uno sobre `(momento)`.
- **Qué no se sabe.** Cuánto espera hoy la persona de guardia. Con 60 000 filas, el recorrido completo tarda unos pocos milisegundos en una computadora común. Puede que la demora venga de otro lado, y ningún índice la arregle. Tampoco se sabe qué otras consultas hay.

Si elegiste la 1 con una razón que sale del caso, por ejemplo que preferís que ninguna de las dos recorra todo, tu respuesta se sostiene si también dice qué paga: P lee cuarenta veces más renglones de los que devuelve. Lo que no se sostiene es «es la mejor porque las dos dicen SEARCH».
