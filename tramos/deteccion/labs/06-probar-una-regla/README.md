# Probar una regla de detección

Caso ficticio. La Biblioteca Rodante Amancay quiere un aviso si alguien exporta la lista de socios poco después de usar `sudo` en el mismo equipo. Acá se escriben primero los casos, después la regla en SQL, y al final se rompe la regla para ver si los casos lo descubren.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL. Todos los registros son inventados y los programas solo leen archivos de esta carpeta.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `preparar.sh` | Crea `trabajo/` con los archivos para completar. |
| `trabajo/casos.csv` | Tus ocho eventos de prueba, uno por renglón. |
| `trabajo/test_regla.py` | Las pruebas, con `unittest`. Le falta una, que escribís vos. |
| `trabajo/regla.sql` | La regla, para completar. |
| `trabajo/regla.yml` y `trabajo/ficha.md` | La misma regla en Sigma y su ficha. Ningún programa las revisa. |
| `datos/dia.csv` | Cuatro horas de registros de dos fuentes, en la tabla `eventos`. |
| `correr.py` | Muestra el día o corre la regla sobre él. |
| `apoyo.py` | Lo que usan las pruebas: la tabla, `agregar` y `avisos`. |
| `check.sh` | Revisa los casos, la regla y las pruebas. |

`rotas/` trae cuatro versiones con un error cada una, y `revisar.py` sabe las respuestas: abrilos en la parte 4 de la práctica. `probar.sh` es para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/casos.csv
bash check.sh casos
nano trabajo/test_regla.py
nano trabajo/regla.sql
bash check.sh regla
bash check.sh rotas
python3 correr.py ver
python3 correr.py senales
python3 correr.py
```

Para correr las pruebas con el informe de `unittest`: `cd trabajo`, `python3 -m unittest` y `cd ..`. `bash check.sh`, sin nada más, revisa las tres partes. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

En `casos.csv` la hora va como `14:05:00`. En `avisa` valen `sí`, `si`, `yes` y `no`. Podés separar con comas o con punto y coma.

La regla tiene que ser una sola consulta `SELECT`, devolver una columna `id` y traer una fila por exportación. Se acepta cualquier manera de escribirla que cumpla la hipótesis.

## Si algo falla

- **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No hay trabajo/»**: falta `bash preparar.sh`.
- **«tiene 7 datos y van 8»**: a ese renglón le falta o le sobra una coma. Un dato vacío son dos comas seguidas.
- **«SQLite no pudo correr la regla»**: el mensaje dice cerca de qué está el problema. Con `near "AND"`, mirá si quedó un hueco `____` o un paréntesis sin cerrar.
- **`IndentationError`**: `test_repetida` tiene que empezar en la misma columna que `test_casos`, con espacios.
- **«tenía que avisar y calló»** o **«avisó y no tenía que avisar»**: cargá esa situación como un caso propio y mirá qué condición la decide.
- **«avisó más de una vez por la misma exportación»**: con un `JOIN` sale una fila por cada `sudo`. Usá `EXISTS`, o `SELECT DISTINCT`.
- **«Tus pruebas fallan con una regla que cumple la hipótesis»**: el error está en la prueba. Releé qué espera ese caso.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, en menos de un minuto: toma los casos, la prueba y la regla publicados en la solución, compara las salidas publicadas en los dos idiomas con las que salen, da por buenas otras maneras de escribir la regla y rechaza las equivocadas. También comprueba las afirmaciones del error plantado y el caso de la parte 7.
