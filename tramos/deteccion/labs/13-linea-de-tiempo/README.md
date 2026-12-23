# Línea de tiempo

Caso ficticio. La Biblioteca Rodante Amancay investiga qué pasó el 19 de enero de 2027, cuando su agente de IA leyó 340 archivos de socios sin permiso para hacerlo. Hay treinta eventos de cinco equipos, y ningún reloj marca igual que otro. Se practica a corregir las horas, a decir qué orden no se sabe y a contar el caso sin afirmar de más. El programa lee y escribe en esta carpeta: no usa la red ni necesita permisos especiales.

Hace falta Python 3.9 o posterior. No se instala nada ni hacen falta cuentas. En Windows el comando puede ser `py` en lugar de `python3`.

Es el caso de la clase 12 del tramo, resumido en la práctica. Los `id` son propios de este laboratorio, y también los eventos que no son del agente. El texto de `donacion-83.txt` está acortado.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/eventos.csv` | Los treinta eventos, con las columnas del tramo. `hora` es la que **marcó** el reloj de ese equipo. |
| `datos/relojes.csv` | Cuántos segundos marcaba de más cada reloj, con su margen, desde cuándo y hasta cuándo. |
| `datos/atrasado.csv` | El registro que llega en la parte 6. No lo abras antes. |
| `taller.py` | Prepara los archivos, muestra los eventos, corre tus funciones y comprueba. |
| `preparar.sh` y `check.sh` | Atajos en Bash para `taller.py preparar` y `taller.py comprobar`. |

`revisar.py` tiene las respuestas: abrilo después de la parte 6. `probar.sh` es para quien mantiene la clase.

En `trabajo/`, que crea `preparar`, completás:

| Archivo | Qué va |
| --- | --- |
| `a-mano.csv` | Seis horas corregidas en papel: `id`, `corregida` y `margen` |
| `orden.py` | Dos funciones: `corregir` y `en_duda` |
| `linea.csv` | Lo escribe `armar`: `id`, `equipo`, `marcada`, `corregida` y `margen`, por hora corregida |
| `pares.csv` | Lo escribe `armar`: `uno`, `otro`, `distancia` y `margenes` |
| `renglones.txt` | Ocho bloques con cita, hora, hecho, deducción, hueco y lo que pasó antes |
| `alcance.txt` | Los rastros, y qué está tocado: seguro, quizás o fuera |
| `alcance-2.txt` y `cambios.txt` | Los crea `atrasado`, para la parte 6 |

## Usarlo

Desde esta carpeta:

```sh
python3 taller.py preparar
python3 taller.py mostrar
bash check.sh a-mano
python3 taller.py armar
python3 taller.py mostrar corregida
python3 taller.py mostrar original
bash check.sh linea
python3 taller.py atrasado
bash check.sh
```

`bash check.sh`, sin nada más, revisa las seis partes: `a-mano`, `linea`, `pares`, `renglones`, `alcance` y `atrasado`. Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar` otra vez.

## Qué acepta `check.sh`

- **Las horas,** solas (`14:06:03`) o con la fecha (`2027-01-19T14:06:03Z`).
- **Los pares,** en cualquier orden. Para escribir `pares.csv` a mano alcanza con `uno` y `otro`.
- **Los CSV,** con coma o con punto y coma, como los guardan algunas planillas.
- **Los bloques,** en cualquier orden y con más de ocho. Un acto que anotaron dos fuentes se puede citar con una o con las dos.
- **En inglés también:** `cites`, `time`, `fact`, `deduced`, `gap` y `after`; `certain`, `maybe` y `out`.

**No lee tus frases.** Mira que no falten, y nada más: compararlas con la solución te toca a vos.

## Si algo falla

- **`No such file or directory`** o **«Falta trabajo/»**: no estás en la carpeta del laboratorio, o falta correr `preparar`.
- **«corregir() tiene que devolver una hora»**: la función sigue con `return None`, o devuelve un número. Tiene que devolver la hora ya corregida.
- **«en_duda() tiene que devolver True o False»**: le falta un `return`, o devuelve otra cosa.
- **«trabajo/orden.py dio un error»**: el mensaje dice en qué renglón. Los de adentro de una función van con cuatro espacios.
- **«¿sumaste lo que había que restar?»**: si el reloj adelanta, la cosa pasó antes de lo que marca.
- **«los anotó el mismo reloj»**: ese par no está en duda, aunque los márgenes se toquen.
- **«los relojes no alcanzan para decir que… fue antes»**: sacá ese id de «después de». Si el orden sale de la lógica, va en «se deduce».
- **«un bloque tiene dos veces…»**: falta un renglón vacío entre dos bloques.
- **«Primero dejá cerrada tu versión de alcance.txt»**: `atrasado` espera a que la parte 5 esté bien. Si te trabaste, compará con la parte 5 de la solución y anotá qué cambiaste.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal con lo que publica la solución, en los dos idiomas. Da por buenas otras formas de escribir lo mismo, rechaza las equivocaciones más probables y compara las salidas publicadas con las que salen. No toca `trabajo/`.

Los registros están escritos a mano. Las personas, las cuentas y las direcciones son inventadas.
