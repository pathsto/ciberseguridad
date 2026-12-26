# De alertas a una cola de casos

Caso ficticio. A la Biblioteca Rodante Amancay le llegaron 60 alertas en un día. Acá se juntan en casos, primero a mano y después con un programa, y se ordenan con un criterio escrito.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. En Windows sirve WSL. Todos los datos son inventados y los programas solo leen archivos de esta carpeta.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/alertas.csv` | Las 60 alertas, en orden de llegada y ya con su contexto. |
| `datos/equipos.csv` | El inventario: la importancia de cada equipo, con fuente y fecha. |
| `datos/calendario.csv` | Los trabajos previstos de ese día. |
| `preparar.sh` | Crea `trabajo/` con los archivos para completar. |
| `trabajo/mano.csv` | Las primeras quince alertas, para agrupar a mano. |
| `trabajo/criterio.md` | Tu criterio, escrito. Ningún programa lo revisa. |
| `trabajo/cola.py` | El programa, con seis huecos y tres pesos para completar. |
| `ver.py` | Muestra alertas, casos y colas. Sin nada más, dice qué órdenes tiene. |
| `apoyo.py` y `cargar.py` | Leen los datos, resumen un caso y traen tu programa. |
| `check.sh` | Revisa lo que escribiste. |

`revisar.py` trae resuelta la regla que junta alertas: abrilo al terminar la parte 4 de la práctica. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Las columnas de las alertas

| Columna | Qué dice |
| --- | --- |
| `id` | Número de llegada. Una alerta puede llegar después que otra más nueva. |
| `hora` | Cuándo pasó, en UTC. |
| `gravedad` | La que puso la herramienta: alta, media o baja. |
| `identidad` | Quién actuó, ya unificado. `(compartida)` quiere decir que la usan varias personas. Vacío: no se sabe. |
| `equipo` y `origen` | Dónde pasó, y desde qué dirección se actuó. |
| `importancia` | La del equipo, según el inventario: alta, media o baja. |
| `evidencia` | `dos fuentes`: dos registros distintos muestran lo que preocupa. `una fuente`: lo muestra uno solo. `indicio`: puede apuntar a un problema, pero no lo muestra. |
| `espera` | `ahora`: sigue y cada rato es peor. `hoy`: hay una hora conocida a partir de la cual es peor. `igual`: esperar no cambia nada que se sepa. |
| `previsto` | El renglón del calendario que explica esa alerta entera, si hay uno. |

Un dato vacío quiere decir que no se sabe.

En un caso con varias alertas, cada factor toma el valor más alto. Si a alguna le falta el dato, el del caso solo se sabe cuando otra ya tiene el más alto. Las alertas que explica el calendario no cuentan, salvo que el calendario las explique a todas.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 ver.py alertas 15
nano trabajo/mano.csv
bash check.sh mano
python3 ver.py ip
nano trabajo/cola.py
bash check.sh casos
python3 ver.py caso A01
python3 ver.py gravedad
bash check.sh cola
python3 ver.py cola
python3 ver.py mover evidencia 3
python3 ver.py barrido
python3 ver.py huecos
```

`bash check.sh`, sin nada más, revisa todo. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

En `mano.csv` el nombre del caso es libre: `1`, `a` o `mostrador`. Dos alertas van juntas si llevan el mismo.

El verificador no compara tu orden con uno correcto, porque no hay uno solo. Mira que cumpla lo que pide cualquier criterio de esta clase: un valor más alto nunca baja un caso, un dato que falta se ve y no cuenta como el más bajo, lo previsto va después de algo igual sin explicar, y los mismos datos dan el mismo orden.

## Si algo falla

- **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No hay trabajo/»**: falta `bash preparar.sh`.
- **«queda un hueco ____ en «agrupar»»**: a esa función de `cola.py` le falta algo. Si el hueco es de una parte que todavía no hiciste, seguí la práctica.
- **«Python no la entiende»**: mirá esa línea y la anterior. Suele ser un paréntesis, unas comillas o un `=` donde va `==`.
- **`KeyError`**: el nombre de la columna está mal escrito. Van entre comillas, como en `a["identidad"]`.
- **«le falta alguna que va con ella»**: buscá la alerta anterior de la misma identidad y el mismo equipo, y contá los minutos.
- **«Tienen la misma clave»**: hay dos casos que tu clave no distingue. Agregale algo que sea distinto en los dos.
- **`mover` o `barrido` no cambian nada**: puede ser un resultado, si tu orden es firme. Si tampoco cambia con pesos muy distintos, como 1 y 20, revisá que `puntaje` use `PESOS`.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, en menos de un minuto: usa los huecos, los casos y los pesos publicados en la solución, compara las salidas publicadas en los dos idiomas con las que salen, da por buenas otras respuestas válidas y rechaza las que no cumplen. También hace las cuentas de las lecturas, del error plantado, de la autoevaluación y del caso de la parte 7.
