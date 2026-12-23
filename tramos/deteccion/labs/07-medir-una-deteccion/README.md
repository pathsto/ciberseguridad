# Medir una regla: cuántas alertas sirven y cuánto se escapa

Caso ficticio. La Biblioteca Rodante Amancay tiene una regla que avisa cuando alguien cambia la base de datos con la biblioteca cerrada. En cuatro semanas dio 400 alertas. Con una muestra de 40 y 30 casos puestos a propósito, se practica a decir qué tan buena es, sobre cuántos casos se midió y qué no se sabe. Al final se abre la lista completa. Los programas leen archivos de esta carpeta: ninguno mira tu red ni la usa.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL o una máquina virtual con Linux.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `regla.sql` | La regla, escrita como una consulta. |
| `consultar.py` | Corre una consulta sobre los registros. Solo lee. |
| `muestra.py` | `sortear` elige 40 alertas; `ver` muestra cada una con las tareas anotadas de esa noche. |
| `rango.py` | Da un rango del 95 % a partir de una muestra. |
| `preparar.sh` | Crea `trabajo/`, con los registros de tu ronda y los archivos para tus respuestas. |
| `check.sh` | Revisa lo que escribiste y dice qué mirar. Con `abrir`, muestra la lista completa. |
| `guardado/` | Las salidas de la ronda 16, para quien no puede correr el laboratorio. `final.txt` tiene las respuestas. |

`generar.py` y `revisar.py` saben las respuestas: abrilos después de la parte 6. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Los registros

`trabajo/registros.db` es una base SQLite con tres tablas. Las horas están en UTC.

- **`eventos`**: lo que anotó la base de la biblioteca, un renglón por hecho. `hora` es cuándo pasó y `hora_llegada`, cuándo llegó el registro. `actor` es la cuenta que lo hizo y `en_nombre_de`, quién se lo pidió al agente. `repite` lleva el id de la primera línea igual, si llegó dos veces. Cada equipo manda además una señal por hora, con `accion` «señal». `accion` y `resultado` se escriben con tilde cuando la llevan: «señal», «éxito». `id` es el archivo y la línea de donde salió, y `origen`, la dirección desde la que se actuó. Las demás columnas son `fuente`, `equipo`, `objeto`, `resultado` y `original` (la línea tal como llegó).
- **`tareas`**: el trabajo previsto con la biblioteca cerrada. Dice cuenta, equipo, `desde`, `hasta` y cuándo se anotó.
- **`alertas`**: las 400 que dio la regla, con el id del evento.

`trabajo/ensayo.db` tiene las mismas tablas, con los 30 casos puestos a propósito.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
nano trabajo/cuenta.py
python3 trabajo/cuenta.py
nano trabajo/respuestas.txt
bash check.sh dia
python3 consultar.py regla.sql
nano trabajo/criterio.txt
bash check.sh prueba
python3 muestra.py sortear
python3 muestra.py ver
nano trabajo/muestra.csv
python3 rango.py 6 30 300
bash check.sh muestra
python3 consultar.py regla.sql ensayo
bash check.sh puestos
bash check.sh abrir
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 16` arma siempre la ronda 16. Para empezar otra, cambiale el nombre a `trabajo/`.

En `muestra.csv`, la decisión es `util`, `no` o `duda`. También valen `útil`, `useful`, `yes`, `inútil`, `not useful` y `doubt`. Si en `por_que` escribís una coma, poné el texto entre comillas. El rango puede ir en alertas (`de 20 a 90`) o en porcentaje (`de 5 % a 22,5 %`), con coma o con punto decimal. En las respuestas con números podés dejar la cuenta a la vista: `3 ÷ 30 = 10 %`.

## Si algo falla

- **«No such file or directory»** o **«No encuentro»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Antes de sortear, escribí tu criterio»**: completá los tres renglones de `trabajo/criterio.txt`, después de los dos puntos y sin cortar el renglón.
- **«Ya sorteaste»**: la muestra se elige una sola vez. Seguí con la que tenés.
- **«cuenta.py: no corre»**: el mensaje trae el error de Python. Lo más común es un renglón con otra sangría.
- **«falta la decisión, o no la entiendo»**: mirá ese renglón de `muestra.csv`. Tiene que quedar así: `A017,util,no hay tarea`.
- **«rango: no sale de tu muestra»**: contá otra vez cuántas pusiste como `util` y corré `rango.py` con ese número, 40 y 400.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Comprueba con otra consulta, escrita aparte, que la lista de respuestas de 30 rondas sea correcta; da por buenas varias formas de contestar lo mismo, también con un rango hecho por otro método, y rechaza los errores más probables. Además compara las salidas publicadas en la clase y en `guardado/` con las que salen. Para rehacer `guardado/`: `bash probar.sh guardar`.

Todo es inventado por `generar.py` a partir del número de ronda. En cada ronda, entre 48 y 108 de las 400 alertas son útiles; entre 1 y 5 problemas de noche se escapan porque su registro llegó tarde, y entre 14 y 30 pasan de día, donde la regla no mira. Los 30 casos puestos se sortean de la misma forma que los problemas de noche, sin los que llegan tarde: por eso nunca se pierde ninguno. Los nombres son ficticios.
