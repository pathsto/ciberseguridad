# Tres registros, una tabla

El laboratorio de la clase 2 de Detección y operaciones de seguridad. Pasa un registro de texto, un CSV y un archivo con un JSON por línea a una sola tabla de SQLite. La Biblioteca Rodante Amancay, sus cuentas y sus registros son ficticios.

**Qué hace falta:** Linux o macOS, con Bash y Python 3.9 o posterior, que ya trae SQLite. No pide `sudo`, no instala nada y no usa la red. En Windows sirve WSL o una máquina virtual con Linux.

Desde la raíz de tu copia del camino:

```sh
cd tramos/deteccion/labs/02-una-misma-forma
bash preparar.sh
cd trabajo
```

`preparar.sh` copia `inicial/` a `trabajo/`. Si `trabajo/` ya existe, no la toca: para empezar de cero, movela a otro lado.

| En `trabajo/` | Qué es |
| --- | --- |
| `datos/` | Los tres registros y `fuentes.json`, la ficha de cada uno. No los cambies |
| `lectores.py` | Un lector por formato. Falta completar `leer_texto` |
| `normalizar.py` | Carga todo en `eventos.db`. No hace falta tocarlo |
| `consulta.py` | `python3 consulta.py "SELECT ..."` consulta la base sin poder cambiarla |
| `cuentas.py` | Las tres cuentas. Vuelve a correr la carga. Con un número, `python3 cuentas.py 7`, elige siempre los mismos diez eventos |

## La ficha de cada fuente

| | `ingresos.log` | `catalogo.csv` | `agente.jsonl` |
| --- | --- | --- | --- |
| Qué anota | Ingresos y uso de `sudo` | Cambios en el catálogo | Acciones del agente de IA |
| Forma | `<llegada>\|<fecha> <hora> <equipo> <accion> [clave=valor ...]`. Un valor con espacios va entre comillas dobles | Ocho campos, sin encabezado. El orden está en `fuentes.json` | Un objeto por línea |
| Zona | Hora local, `-0300` todo el año | La trae cada línea. Si falta, nadie sabe cuál es | La trae cada línea |
| Éxito y fallo | `aceptado` y `rechazado` | `ok` y `error` | `hecho` y `denegado` |

- La hora de llegada la escribe quien recibe la línea, siempre en UTC.
- Toda línea, salvo la señal, tiene que traer un resultado. Las de `ingresos.log` traen además el usuario. En `ingresos.log`, `usuario` va a `actor`; `orden`, a `objeto`; y `desde`, a `origen`. Estas dos últimas pueden faltar.
- Lo que la línea no dice queda en NULL, no en un texto vacío.
- Las horas de la tabla se escriben así: `2026-11-10T11:02:10Z`.
- Un registro ocupa una sola línea del archivo. Una línea en blanco también es una línea: va a `rechazados`.

## El verificador

```sh
bash check.sh
```

Se corre desde la carpeta del laboratorio, o como `bash ../check.sh` desde `trabajo/`. Copia tus programas a una carpeta temporal y no toca tu `eventos.db`. Carga los datos de la práctica y después otros, armados al azar, de los que sabe qué tiene que salir. Cada renglón empieza con `bien` o con `FALLA`, y termina con 0 solo si está todo bien. `bash check.sh 1234` repite siempre las mismas líneas.

Mira las tablas y no el código. Un motivo de rechazo puede decir cualquier cosa, mientras no esté vacío. No revisa tus predicciones ni tus explicaciones.

## Si algo falla

- `No such file or directory` o `can't open file`: no estás en `trabajo/`.
- `ingresos.log: falta completar su lector`: todavía está la línea `raise NotImplementedError`.
- `unable to open database file` en `consulta.py`: falta correr `python3 normalizar.py`.
- `no such table: eventos` en `cuentas.py`: lo mismo. Borrá el `eventos.db` vacío que quedó y cargá.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- `AttributeError: 'NoneType' object has no attribute 'pop'`: tu lector no devuelve nada. Falta `return`.
- Cambiaste el lector y la tabla sigue igual: borrá `eventos.db` y cargá de nuevo.
- `… cambió desde la última carga`: algún archivo de `datos/` es distinto. Volvé a copiarlo de `inicial/datos/`, borrá `eventos.db` y cargá.

## Mantenimiento

`bash probar.sh` toma el lector publicado en la solución, corre la práctica en una carpeta temporal y compara las salidas con las de la clase. También prueba que `check.sh` acepte otras formas válidas y rechace lectores que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
