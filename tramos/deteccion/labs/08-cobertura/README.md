# Qué se vería y qué no

Caso ficticio. La Biblioteca Rodante Amancay tiene nueve equipos, diez hipótesis de cosas que podrían pasar y seis reglas. Con los registros de un día y la lista de pruebas de cada regla, se practica a armar una tabla que diga dónde se enteraría y dónde no. Todo lee una base local: no se usa la red, no se miran registros de tu computadora y no se ejecuta ninguna técnica. Las pruebas de las reglas son filas ya escritas.

Necesitás Python 3.9 o posterior, que ya trae SQLite, en Linux, macOS o Windows. No se instala nada ni hacen falta cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `cobertura.py` | Prepara la práctica, muestra tablas, corre consultas y trabaja sobre copias. |
| `datos.sql` | Las hipótesis, el alcance, las formas, las reglas y las pruebas. |
| `senales.sql` | Cuántas señales llegaron de cada fuente de cada equipo. |
| `ejemplo.sql` | La consulta de la tercera lectura. |
| `R1.sql` | La regla R1, que corre sobre la tabla `ensayo`. |

`preparar` crea `trabajo/`, con la base `cobertura.db` y tres archivos para completar: `a-mano.csv`, `cobertura.sql` y `decision.csv`.

`revisar.py` tiene la cuenta con la que se compara tu consulta: abrilo después de la parte 3. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 cobertura.py preparar
python3 cobertura.py tabla pruebas
python3 cobertura.py consulta senales.sql
python3 revisar.py mano
python3 cobertura.py consulta trabajo/cobertura.sql
python3 revisar.py consulta
python3 cobertura.py quitar archivos
python3 cobertura.py resumen
python3 cobertura.py simular T1 T6
python3 revisar.py decision
```

En Windows el comando puede ser `py` en lugar de `python3`. Con Bash también sirven `bash preparar.sh` y `bash check.sh`, que sin nada más revisa las tres cosas. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las tablas

| Tabla | Una fila es… |
| --- | --- |
| `eventos` | una línea de un registro. La señal de cada hora es una fila más, con `accion` «señal» |
| `periodo` | el día que se revisa: `desde` entra y `hasta` no |
| `equipos` | un equipo que tendría que mandar registros |
| `hipotesis` | algo que podría pasar, y la fuente donde dejaría rastro |
| `alcance` | un equipo donde podría pasar una hipótesis |
| `formas` | una manera de hacer lo que dice la hipótesis |
| `reglas` | una regla, con la versión que corre hoy |
| `pruebas` | una prueba de una regla en un equipo: qué versión, qué se esperaba y qué salió |
| `ensayo` | un evento de prueba para `R1.sql` |

`eventos` tiene las columnas de todo el tramo: `id`, `hora` y `hora_llegada` en UTC, `fuente`, `equipo`, `actor`, `en_nombre_de`, `accion`, `objeto`, `resultado`, `origen`, `original` y `repite`. `id` es el archivo y el número de línea, `origen` es la dirección desde la que se actuó, si la línea la dice, y `repite` guarda el `id` de la primera línea igual. En esta clase, cada equipo manda sus propios flujos de red, y `base` guarda también lo que se lee, no solo los cambios.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No encuentro trabajo/cobertura.db»**: falta correr `preparar`.
- **«todavía no tiene una consulta»**: el archivo está vacío o tiene solo comentarios. Fijate si lo guardaste.
- **«SQLite no pudo correr la consulta»**: el resto del mensaje dice cerca de qué palabra está el problema. Los más comunes son una coma de más antes de `FROM` o un paréntesis sin cerrar.
- **«faltan … estados»**: quedó alguna fila de `a-mano.csv` sin completar.
- **«revisá «…»»**: ese estado no coincide. Volvé a hacer las preguntas en orden: el dato, la regla, la prueba.
- **«sale 2 veces y va una sola»**: una unión repitió la fila.
- **«al quitar los registros de … no»**: algún estado no sale de `eventos`.
- **«con otros no»**: hay un día, un equipo o una hipótesis escritos en la consulta, o una condición que con los datos de la clase no se nota.

`trabajo/otra.db` es una base como la tuya, con otros datos. Para mirarla, cambiale el nombre a la tuya, poné esta en su lugar como `cobertura.db` y después volvé a dejarlas como estaban.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Corre la consulta publicada en la solución, prueba otras válidas y rechaza las que tienen los errores previsibles, cada una por la fila que corresponde. También comprueba que las salidas publicadas en la clase, en los dos idiomas, sean las que salen. No toca `trabajo/`.
