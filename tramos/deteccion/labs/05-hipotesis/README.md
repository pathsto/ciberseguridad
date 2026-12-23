# Fichas para buscar una hipótesis

Caso ficticio. La Biblioteca Rodante Amancay guarda registros de cuatro fuentes, y cada fuente de cada equipo manda una señal por hora. Con dos semanas guardadas en SQLite se practica a escribir qué se vería si una sospecha fuera cierta, a buscarlo y a decir qué contesta la búsqueda. Todo lee archivos locales: no se usa la red ni se miran registros de tu computadora.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con las dos bases y las fichas para completar. |
| `consultar.py` | Corre una consulta, escrita en el comando o en un archivo `.sql`. Abre la base solo para leer. |
| `check.sh` | Revisa tus fichas y dice qué mirar. |

Dentro de `trabajo/`:

| Archivo | Qué es |
| --- | --- |
| `semana.db` | La semana del caso, siempre la misma. |
| `h1.sql`, `h2.sql` y `h3.sql` | Las fichas de las tres sospechas: comentarios arriba y tu consulta abajo. |
| `antes/` | La copia de lo que escribiste antes de buscar. La crea `check.sh antes`. |
| `otra.db` y `otra.sql` | La semana de la parte 5 y su ficha. |
| `numero.txt` | El número de ronda de la otra semana. |

`armar.py`, `revisar.py` y `datos/` tienen lo que hay que encontrar: abrilos después de la parte 5. `probar.sh` y `probar.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/h1.sql
bash check.sh antes
python3 consultar.py trabajo/semana.db trabajo/h1.sql
python3 consultar.py trabajo/semana.db "SELECT * FROM tareas"
bash check.sh 1
bash check.sh otra
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3 de la otra semana. Para empezar de nuevo, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las cuatro fichas. En `resultado` valen también `appears`, `does not appear` y `cannot be seen`, y donde va `ninguno` o `nada`, `none`.

## Las tablas

`eventos` tiene una fila por línea de registro:

| Columna | Qué guarda |
| --- | --- |
| `id` | El archivo y el número de línea de donde salió, como `base.log:12` |
| `hora`, `hora_llegada` | Cuándo pasó y cuándo se guardó, en UTC |
| `fuente`, `equipo` | De qué registro es y qué equipo lo mandó |
| `actor`, `en_nombre_de` | La cuenta que actuó y, si es el agente, quién se lo pidió |
| `accion`, `objeto`, `resultado` | Qué hizo, sobre qué y cómo salió. La señal es una `accion` más |
| `origen` | La dirección desde la que se actuó, si la línea la dice |
| `original` | La línea tal cual |
| `repite` | Si es igual a una línea anterior de la misma fuente, sin contar la llegada, el `id` de la primera |

Un dato que la fuente no trae queda en `NULL`. Las `accion` llevan tilde y eñe: `señal`, `conexión`.

- `tareas`: lo que se le pidió al agente en la semana del caso. `objetos` es un patrón para `LIKE`, y «hasta» no entra.
- `destinos`: los destinos de internet conocidos, con su dirección y su puerto.
- `esperados`: qué equipos mandan cada fuente.

## Qué revisa `check.sh`

Corre tu consulta sobre los registros. Después la corre sobre una copia en memoria a la que le agrega una fila por vez: algunas son de la sospecha y tienen que salir, y otras se le parecen y no. Así vale cualquier consulta que busque lo mismo. También cuenta las señales de la fuente, los equipos y el plazo de tu ficha. **No lee los textos libres:** esos los comparás con la solución.

La consulta tiene que ser una sola y mostrar la columna `id`, menos la de la tercera ficha.

## Si algo falla

- **«No such file or directory»** o **«No encuentro trabajo/semana.db»**: no estás en la carpeta del laboratorio, o falta correr `preparar.sh`. `pwd` muestra en cuál estás.
- **«near … syntax error»**: mirá la palabra que nombra y la línea anterior. Suele faltar una coma, una comilla o un `AND`, o queda un `____` sin completar.
- **«no such column»**: un texto va entre comillas simples, `'base'`. Sin ellas, SQLite busca una columna con ese nombre.
- **«falta la consulta»**: tiene que estar al final del archivo, sin `--` adelante.
- **«prueba de control: agregué … y tu consulta no lo encontró»**: el aviso dice qué fila agregó y a qué hora. Buscá qué condición la deja afuera.
- **«prueba de control: agregué … y tu consulta lo trajo»**: esa fila no es de la sospecha. Falta una condición.
- **«senales: esos números no salen»**: es una señal por hora y por equipo, y solo entre tu «desde» y tu «hasta».
- **«huecos: revisá las horas»**: va desde la primera hora sin señal hasta la próxima que la tiene, en punto.
- **«después de buscar cambiaste…»**: se puede. Escribí en `cambios` qué cambiaste y por qué.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a la carpeta.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto: da por buenas varias consultas distintas, rechaza las equivocadas más probables y resuelve 60 rondas por otro camino que el de `revisar.py`. También comprueba que las salidas publicadas en la clase sean las que salen.

Los hechos de la semana del caso están en `datos/`, junto con las señales, y la otra semana la inventa `armar.py`. Las direcciones de internet son de los rangos de documentación.
