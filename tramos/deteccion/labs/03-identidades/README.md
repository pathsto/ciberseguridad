# Unir eventos por identidad

Caso ficticio. La Biblioteca Rodante Amancay junta en una tabla lo que anotaron cuatro registros: los ingresos a los equipos, los cambios en su base, las conexiones a internet y las acciones de un agente de IA. Cada uno nombra a la gente a su manera. Se practica a completar una tabla que dice quién tuvo cada nombre y cuándo, a unirla con los eventos en SQL y a comprobar que no se perdió ni se repitió ninguno.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux. Nada usa la red.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/altas.csv` | Altas y bajas de cuentas, en hora local (`-03:00`). |
| `datos/prestamos.csv` | Qué equipo tuvo cada dirección, en UTC. |
| `datos/permisos.csv` | Los permisos que recibió el agente, en UTC. |
| `datos/eventos.csv` | Los 20 eventos de los que sale la tabla `eventos`. En la base están completos y con su id. |
| `preparar.sh` | Crea `trabajo/`, con la base y los archivos para completar. |
| `amancay.py` | `mostrar` escribe un CSV en columnas, `cargar` lleva tu tabla a la base y `consultar` corre una consulta de SQL. |
| `pisados.sql` | Busca períodos que se pisan. |
| `union.sql` | El punto de partida de la unión. Trabajá en la copia que queda en `trabajo/`. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

`revisar.py` sabe las respuestas: abrilo después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/identidades.csv
bash check.sh tabla
python3 amancay.py cargar trabajo/identidades.csv
nano trabajo/prediccion.csv
bash check.sh prediccion
nano trabajo/union.sql
python3 amancay.py consultar trabajo/union.sql
bash check.sh union
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash check.sh`, sin nada más, revisa las tres partes. Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar.sh` otra vez.

- **`identidades.csv`**: el orden de las filas no importa. `irene-paz` e `Irene Paz` son lo mismo. La marca puede ser `(compartida)` o `(shared)`. Una hora con su zona, como `2026-12-02T10:00:00-03:00`, también vale: se guarda en UTC. Las líneas que empiezan con `#` no cuentan.
- **`prediccion.csv`**: si nadie corresponde, va `ninguna`. Para la cuenta compartida vale también `dudoso`.
- **`union.sql`**: tiene que ser una sola consulta y dar las columnas `id`, `quien`, `a_pedido_de` y `grupo`. Puede tener otras y estar escrita de otra manera.
- **`unidos`**: es el nombre con el que `consultar` te deja usar el resultado de `trabajo/union.sql` adentro de otra consulta. `consultar` no puede cambiar la base.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a esa carpeta.
- **«falta»**: ese nombre está en un papel y no en tu tabla, o no en esa fuente.
- **«revisá «desde»»** o **«revisá «hasta»»**: mirá si el papel está en hora local. Si lo está, sumá tres horas.
- **«hay períodos que se pisan»**: dos filas del mismo nombre valen a la vez. La hora en que termina una puede ser la misma en que empieza la otra.
- **«no entiendo la hora»**: falta la `Z` del final, o la forma no es `2026-12-01T15:00:00Z`.
- **«van cinco datos»**: contá las comas. Un «hasta» vacío deja la fila terminada en una coma.
- **«SQLite no pudo correr la consulta»**: el final del mensaje dice cerca de qué palabra. Suele ser un `AND` o un paréntesis que falta.
- **«sale 2 veces»**, **«se perdió»**: compará las condiciones de `ON` con la lectura 3.
- **Da filas de más o identidades vacías, y la consulta está bien**: puede haber quedado cargada otra tabla. Corré de nuevo `python3 amancay.py cargar trabajo/identidades.csv`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en unos segundos: acepta varias formas de escribir la misma tabla y la misma unión, rechaza los errores más probables y comprueba que las salidas publicadas en la clase sean las que salen. La respuesta esperada se calcula en Python, sin SQL. Las 40 bases de la comprobación las inventa `ronda`, en `revisar.py`, siempre iguales.

Las direcciones son privadas y las MAC, de `00:00:5e:00:53:xx`, el rango reservado para ejemplos.
