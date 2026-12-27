# Dos árboles y cuatro copias

Un caso inventado. Separás lo que alguien pidió de lo que dejó quien entró, cerrás la entrada, elegís una copia de la base y volvés a cargar lo legítimo. **Nada de lo que hay en los árboles se ejecuta ni se instala:** son textos. Las claves son de ejemplo, el laboratorio no se conecta a nada y no mira tu computadora.

Necesitás Python 3.9 o posterior, que ya trae SQLite. No hacen falta internet, cuentas ni permisos especiales. En el caso, el equipo se reinstala con Debian 13; el laboratorio no instala nada. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `equipo.py` | Prepara la práctica y prueba cada regreso sobre un árbol. |
| `base.py` | Muestra una copia y restaura una en una base nueva. |
| `revisar.py` | Revisa lo que escribiste. Tiene los criterios: abrilo después de terminar. |
| `comun.py` | Cómo se lee cada archivo. |
| `datos.py` | Arma los árboles, las copias y los textos. Tiene las respuestas: para después. |
| `solucion/` | Los archivos de la solución, en español y en inglés. Para después. |

`preparar` crea `trabajo/`, con esto adentro:

| Carpeta o archivo | Qué es |
| --- | --- |
| `referencia/`, `sospechoso/` | La configuración de `tienda`: la guardada en marzo y la de la copia del disco |
| `copias/` | Cuatro copias diarias de la base |
| `caso/` | La línea de tiempo, las credenciales, los trabajos, el alcance, las fechas, la lista de precios, el registro y las confirmaciones |
| `cambios.csv`, `copias.csv`, `decisiones.csv`, `informe.txt`, `bitacora.csv` | Para completar |

`python3 equipo.py preparar en` lo prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 equipo.py preparar
python3 revisar.py cambios
python3 equipo.py regresos sospechoso
cp -Rp trabajo/referencia trabajo/reparado
python3 equipo.py regresos reparado
python3 revisar.py primera
python3 base.py ver copia-14
python3 revisar.py copias
python3 base.py restaurar copia-NN
python3 revisar.py base
python3 revisar.py
```

El último revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Sin `diff`, `python3 equipo.py comparar` muestra los renglones distintos. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Cómo se escribe cada cosa

- **`cambios.csv`:** un renglón por cambio. En `archivo`, el camino, como `/etc/hostname`. En `trabajo`, su código o `nadie`.
- **`copias.csv`:** en `abre` y `sirve`, `si` o `no`.
- **`decisiones.csv`:** `cargar`, `no-cargar`, `ya-esta` o `dudosa`, y su motivo.
- **`informe.txt`:** `radio:` y `club:` empiezan con `limpiar` o `reinstalar`. `para_abrir:` lleva al menos tres condiciones separadas con punto y coma. `se_vigila_hasta:` lleva una fecha como `2027-08-20T12:00Z`.
- **`bitacora.csv`:** las nueve columnas que explica la práctica. En `tipo` va `hecho`, `decision`, `accion` o `pregunta`.

Si un texto lleva una coma, va entre comillas dobles.

## Qué revisa `revisar.py`

- **Los cambios:** que cada archivo distinto esté, con los trabajos que lo explican, y con `nadie` si algo queda sin explicar.
- **El equipo:** prueba cinco caminos de regreso en `reparado/`. Después mira que cada archivo sea la referencia más lo que dicen los trabajos. No importan los comentarios, los espacios, el orden de las claves o de `avisos_a` ni si las dos órdenes de `sudo` van en una regla o en dos. No puede quedar un archivo que ningún trabajo explique, aunque no haga nada.
- **Las copias y la base:** compara filas, precios y total.
- **El informe y la bitácora:** busca claves, números, nombres y fechas.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. **No lee si tus motivos son buenos:** eso lo comparás con la solución.

**No dice que el equipo esté limpio.** Mira solo esos árboles y esa base. En un equipo de verdad hay más lugares donde alguien puede dejar algo, y hay que mirar también los dueños y los permisos de cada archivo, que acá no se comparan.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **`cp` creó `reparado/referencia/`**: ya existía `reparado/`. Cambiale el nombre y copiá de nuevo.
- **«queda un archivo que ningún trabajo explica»**: puede ser algo ajeno, o una copia que dejó tu editor, como `respaldo.sh~`.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **«no está guardado en UTF-8»**: volvé a guardar el archivo con esa opción del editor.
- **`find` no muestra nada**: al copiar `trabajo/` a otro lado se pueden perder las fechas. Prepará de nuevo.
- **Una planilla cambió las horas:** abrí los `.csv` con un editor de texto.

## Para tu proyecto

`armar_copias()`, en `datos.py`, hace las copias desde una lista de operaciones y otra de cambios hechos directo en la base. `regresos()`, en `equipo.py`, prueba las cinco formas de volver sobre cualquier carpeta con estos mismos archivos. Copialos y cambiales los datos.
