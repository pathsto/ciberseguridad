# Doce alertas y cuatro papeles

Caso ficticio. La Biblioteca Rodante Amancay tiene doce alertas que dicen poco: una regla, una hora y un equipo. Se practica a sumarles lo que ayuda a decidir (de quién era el equipo, qué hace la cuenta, si había un cambio previsto y si la dirección está señalada), con la fuente y la fecha de cada dato, y a que ese agregado no invente nada.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux. Nada usa la red: ninguna dirección se consulta de verdad.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/alertas.csv` | Las doce alertas, en UTC. `evento` dice de qué línea de los registros salió cada una; esos registros no vienen en este laboratorio. |
| `datos/inventario.csv` | Los equipos, con su dueño y su importancia. |
| `datos/cuentas.csv` | Las cuentas, con su identidad y su rol. |
| `datos/cambios.csv` | Los cambios previstos: en qué equipo, a cargo de qué cuenta y a qué hora. |
| `datos/sospechosas.csv` | Una lista inventada de direcciones señaladas. |
| `datos/fuentes.csv` | Hasta qué día está al día cada papel. |
| `preparar.sh` | Crea `trabajo/`, con la base y los archivos para completar. |
| `amancay.py` | `mostrar` escribe un CSV en columnas, `ver` muestra lo que da tu consulta y `consultar` corre otra consulta de SQL. |
| `contexto.sql` | La consulta que vas a corregir. Trabajá en la copia que queda en `trabajo/`. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

En los cuatro papeles, cada fila vale desde `desde`, inclusive, hasta `hasta` (o `vence`), que ya no entra. Un `hasta` vacío quiere decir que sigue vigente. `anotado` es el día en que alguien escribió la fila.

`revisar.py` sabe las respuestas: abrilo después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/filas.csv
bash check.sh filas
python3 amancay.py ver
nano trabajo/contexto.sql
python3 amancay.py ver AL-06
bash check.sh contexto
nano trabajo/afuera.csv
bash check.sh afuera
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash check.sh`, sin nada más, revisa las tres partes. Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar.sh` otra vez.

- **`filas.csv`**: en cada celda va el id de una fila, como `I1`, o `ninguna`.
- **`contexto.sql`**: tiene que ser una sola consulta y conservar los nombres de las columnas. Puede tener otras y estar escrita de otra manera. Los textos que agrega, como `sin dato`, quedan como están en el archivo o en la consigna.
- **`afuera.csv`**: `si` o `no`, y un motivo con tus palabras. El programa mira que haya un motivo, pero no lo lee: lo comparás vos con la solución.
- **`contexto`**: es el nombre con el que `consultar` te deja usar el resultado de tu consulta adentro de otra. `consultar` no puede cambiar la base.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a esa carpeta.
- **«sale 2 veces»**: esa alerta encontró dos filas en el mismo papel. Mirá si la unión compara las fechas.
- **«se perdió»**: hay un `JOIN` sin `LEFT`, o una condición en `WHERE` que tendría que estar en `ON`.
- **«revisá …»**: el valor no es el que valía a esa hora. Corré `python3 amancay.py ver AL-06`, con tu alerta, y buscá en el papel la fila que dice `fuente`.
- **«quedó vacío»**: escribí qué quiere decir ese vacío, por ejemplo `sin dato`.
- **«Con Amancay da bien, pero con otros datos inventados no»**: suele ser un borde. Compará tus signos `<=` y `<` con los de la unión de `cuentas`.
- **«SQLite no pudo correr la consulta»**: el final del mensaje dice cerca de qué palabra. Suele ser un `AND` o un paréntesis que falta.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en unos segundos: acepta varias formas correctas de escribir lo mismo, rechaza los errores más probables y comprueba que las salidas publicadas en la clase sean las que salen. La respuesta esperada se calcula en Python, sin SQL. Las 40 bases de la comprobación las inventa `ronda`, en `revisar.py`, siempre iguales. En ningún papel hay dos filas del mismo equipo, cuenta o dirección que valgan a la vez; si agregás una, el programa se detiene.

Las direcciones de afuera son de los rangos reservados para ejemplos (`192.0.2.0/24`, `198.51.100.0/24` y `203.0.113.0/24`).
