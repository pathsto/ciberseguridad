# Cuatro semanas de turnos

Caso ficticio. En la Biblioteca Rodante Amancay, tres personas se turnan para atender 112 alertas en 56 turnos. Se practica a medir la carga de cada turno, a fijar un límite, a decidir qué hacer con cada una de ocho reglas y a probar esas decisiones volviendo a pasar las cuatro semanas.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux. Nada usa la red.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/alertas.csv` | Las 112 alertas, en UTC, con su `valor`, el `caso` al que pertenecen, cómo se cerraron y en cuántos minutos. |
| `datos/turnos.csv` | Los 56 turnos: quién atendió, desde qué hora y hasta cuál. `dia` es la fecha en que empieza. |
| `datos/casos.csv` | Qué resultó ser cada caso, si era un problema `real` y, si lo era, cuántas horas podía esperar. |
| `datos/reglas.csv` | Las ocho reglas: cuándo avisa cada una, qué mide su `valor` y su `umbral`. |
| `preparar.sh` | Crea `trabajo/`, con los archivos para completar. |
| `guardia.py` | `mostrar` escribe un CSV en columnas, `ver` muestra lo que da tu consulta, `consultar` corre otra consulta de SQL y `pasar` vuelve a pasar las cuatro semanas con tus decisiones. |
| `por_turno.sql` | La consulta que vas a corregir. Trabajá en la copia que queda en `trabajo/`. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. |

Un `caso` junta las alertas que tienen la misma causa. Un turno va desde `desde`, inclusive, hasta `hasta`, que ya es del siguiente. La cola de horario se mira de lunes a viernes a las 12:00 UTC; no se tienen en cuenta los feriados.

`revisar.py` tiene la referencia: abrilo después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/mano.csv
bash check.sh mano
python3 guardia.py ver
nano trabajo/por_turno.sql
bash check.sh turnos
nano trabajo/limite.txt
bash check.sh limite
nano trabajo/decisiones.csv
python3 guardia.py pasar
bash check.sh decisiones
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash check.sh`, sin nada más, revisa todo. Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar.sh` otra vez.

- **`mano.csv`**: tres números enteros por turno.
- **`por_turno.sql`**: tiene que ser una sola consulta y conservar los nombres de las columnas. Puede tener otras y estar escrita de otra manera.
- **`limite.txt`**: un solo número entero, debajo del comentario.
- **`decisiones.csv`**: `interrumpir`, `horario`, `agrupar`, `corregir` o `retirar`. El `umbral` se completa solo con `corregir`. Si el motivo lleva una coma, va entre comillas dobles. La fecha, como `2026-12-15` o `15/12/2026`.

`pasar` calcula cuándo **llega** cada aviso, no cuándo alguien lo atiende. Y solo puede volver a pasar lo que las reglas de hoy ya avisaron: por eso no deja bajar un umbral.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo»**: `preparar.sh` no pisa lo que hiciste. Cambiale el nombre a esa carpeta.
- **«falta ese turno»**: la unión saltea los turnos sin alertas. Mirá si es un `LEFT JOIN` que empieza por `turnos`.
- **«revisá interrupciones»**: puede ser la hora de comienzo o de final del turno, o un `COUNT(*)` que cuenta como alerta la fila de un turno vacío.
- **«quedó vacío»**: `SUM` da `NULL` si no hay nada para sumar. `COUNT` da 0.
- **«SQLite no pudo correr la consulta»**: el final del mensaje dice cerca de qué palabra. Suele ser una coma o un paréntesis.
- **«no es una de las ocho reglas»**: en `decisiones.csv`, dejá los nombres como estaban. Si el motivo tiene una coma sin comillas, el renglón se corre: fijate también en el responsable y la fecha.
- **«quedan 3 interrupciones»**: corré `python3 guardia.py mostrar datos/alertas.csv` con las horas de ese turno, y mirá qué reglas siguen sonando.
- **Con un límite de 1 no hay manera**: es cierto. El 26 de noviembre de día hubo dos asuntos distintos de dos reglas que tienen que seguir interrumpiendo para no perder un caso real. El límite que sale de la cuenta es otro.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en unos segundos: acepta varias formas correctas de escribir lo mismo, rechaza los errores más probables y comprueba que las salidas publicadas en la clase sean las que salen. Las cuentas esperadas se calculan en Python, sin SQL. Las 30 listas de la comprobación las inventa `ronda`, en `revisar.py`, siempre iguales. Si cambiás un dato, mirá también los números de las lecturas, del error plantado y de la solución.
