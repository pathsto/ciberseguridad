# Unir por tiempo

Caso ficticio. La Biblioteca Rodante Amancay guarda los ingresos a sus equipos y a la base de su catálogo. Con esos registros se practica a buscar cinco ingresos fallidos y después uno correcto, de la misma identidad, en diez minutos. El programa lee archivos y usa SQLite: no abre conexiones, no necesita permisos especiales y no escribe nada fuera de `trabajo/`.

Hace falta Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas. En Windows el comando puede ser `py` en lugar de `python3`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/veinte.csv` | Veinte ingresos de la mañana del 17 de noviembre de 2026. Las señales de esa mañana están completas y se sacaron para que entre en una hoja. |
| `datos/bordes.csv` | El 18 de noviembre entero, con las señales de estas dos fuentes, y las copias de las seis noches anteriores. |
| `datos/identidades.csv` | De quién es cada nombre de cuenta en cada fuente, desde cuándo y hasta cuándo. |
| `taller.py` | Prepara las bases, muestra los ingresos, corre tus consultas y las comprueba. |
| `preparar.sh` y `check.sh` | Atajos en Bash para `taller.py preparar` y `taller.py comprobar`. |

`revisar.py` tiene la cuenta que se usa para comprobar: abrilo después de la parte 5. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

En las dos bases hay dos tablas, `eventos` e `identidades`, y una vista, `ingresos`. Una vista es una consulta guardada que se usa como una tabla. Esta trae solo los ingresos, cada uno con su `identidad`. Las horas están en UTC.

## Usarlo

Desde esta carpeta:

```sh
python3 taller.py preparar
python3 taller.py mostrar
python3 taller.py mostrar --base bordes
bash check.sh a-mano
python3 taller.py correr trabajo/regla.sql
python3 taller.py correr trabajo/regla.sql --base bordes
python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T14:40:00Z
bash check.sh regla
bash check.sh
```

`bash check.sh`, sin nada más, revisa las cuatro partes: `a-mano`, `por-hora`, `regla` y `a-tal-hora`. Para las consultas no mira cómo están escritas: hace la misma cuenta en Python, evento por evento, y compara. Usa las dos bases de la clase y otras doce, hechas al azar en cada corrida.

En las consultas podés sumar columnas, y el orden de las filas no importa. También valen las filas con veredicto `no`. En `a-mano.txt` valen también `alert` y `doubtful`.

Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar` otra vez.

## Si algo falla

- **`No such file or directory`** o **«Falta la base»**: no estás en la carpeta del laboratorio, o falta correr `preparar`.
- **«todavía no tiene una consulta»**: el archivo tiene solo los comentarios del principio. Escribí debajo y guardá.
- **«Falta la columna»**: los nombres tienen que ser los que pide el archivo. Se ponen con `AS`.
- **`no such column`**: revisá el nombre, y que los textos vayan entre comillas simples, como `'fallo'`.
- **`misuse of window function`** o **`misuse of aliased window function`**: usaste el resultado de una ventana en el `WHERE` de la misma consulta. Ponele nombre a esa consulta con `WITH` y filtrá afuera.
- **`near "PARTITION": syntax error`** o **`RANGE with offset PRECEDING/FOLLOWING requires one ORDER BY expression`**: revisá los paréntesis y el orden: `PARTITION BY`, `ORDER BY` con un solo dato, `RANGE`. El mensaje de `preparar` dice tu versión de SQLite, que tiene que ser 3.28.0 o posterior.
- **«no tendría que salir»** o **«falta»**: buscá ese ingreso con `mostrar` y contá a mano. Si dice que falla con otros registros, están en `trabajo/otra.db`: usá `--base otra`.
- **Un caso de exactamente 600 segundos no sale**: puede ser la conversión. `julianday` devuelve fracciones de día y al restar se pierden decimales; con `strftime('%s', …)` son segundos enteros.
- **`(0 filas)` y ningún error**: revisá que `'éxito'` lleve tilde y `'señal'`, eñe, porque `'exito'` es otro texto. Si están bien, revisá que los segundos sean números: `strftime` devuelve texto y hace falta el `CAST`.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal: resuelve las cuatro partes, da por buenas otras formas de escribir la regla, rechaza las equivocaciones más probables y compara las salidas publicadas en la clase con las que salen. No toca `trabajo/`.

Los registros están escritos a mano. Las personas, las cuentas y las direcciones son inventadas.
