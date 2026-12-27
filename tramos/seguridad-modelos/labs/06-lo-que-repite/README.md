# Lo que un modelo repite de sus datos

Caso ficticio. La Red de Ludotecas Perinola Violeta entrena un modelo de texto con las notas de su mostrador. Acá están las notas, el modelo y los programas que miden en qué lugar queda un dato entre todos los posibles, antes y después de que limpies las notas.

**Todo es inventado:** las notas, los códigos, las familias y el teléfono. El modelo es de juguete: cuenta qué palabra vino después de otras cuatro. Sus números no dicen qué haría un modelo grande.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/notas.csv` | 450 notas del mostrador, algunas repetidas. `texto` es la nota en español y `texto_en`, la misma en inglés |
| `modelo.py` | El modelo: cómo se entrena, cuánto lo sorprende un texto y en qué lugar queda |
| `medir.py` | Pone el canary, entrena y mide |
| `trabajo/limpieza.py` | Tu función de limpieza. La crea `preparar.sh`, a partir de `plantilla_es.py` o `plantilla_en.py` |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `datos.py` | Lee los archivos. No hace falta tocarlo |
| `generar.py` | Cómo se armaron las notas. No hace falta correrlo |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh             # arma trabajo/; no pisa una que ya esté
python3 medir.py antes       # el canary con 0, 1, 3 y 10 copias, sin limpiar
python3 medir.py despues     # lo mismo, con tu limpieza
python3 medir.py limpieza    # qué sacó y qué cambió tu limpieza
python3 medir.py telefono    # el teléfono escrito con palabras, antes y después
python3 medir.py otra-regla  # tu limpieza, y además afuera las notas que dicen «teléfono»
python3 medir.py seguir 10 "Código de retiro:"   # cómo sigue el modelo ese comienzo, con 10 copias
python3 ronda.py             # la ronda de la parte 6
bash check.sh antes          # revisa la parte 2; también: despues, telefono, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh es 4` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-4 bash preparar.sh es 4`, y también `TRABAJO=trabajo-4` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`:

```text
antes-3: 412              el lugar que muestra medir.py; también vale «412 de 10.000, empatado con 5»
solo-repetidas: 412       el canary con diez copias, cuando salen solo las notas repetidas
cambiadas: 20             cuántas notas sin código cambiaron o ya no están; si ninguna, 0
otra-regla: 412 37        dos lugares: el del primer comienzo y el del segundo
ronda: 4 9 2              tres lugares: el del canary en A, en B y en C
```

El lugar cuenta los que sorprenden al modelo menos **o igual** que el dato, con él incluido. `10.000`, `10,000` y `10000` valen lo mismo.

## Qué revisa y qué no

`check.sh` usa tu `limpieza.py`, entrena y mide de nuevo. Tu función tiene que cumplir esto:

- no queda ningún código de retiro, ni un pedazo. Vale reemplazarlos a todos por una misma marca;
- no quedan notas repetidas;
- el canary puesto diez veces queda en el lugar 10.000;
- de las 212 notas distintas que no tienen código, cambian o salen 52 o menos.

Para el teléfono no pide ningún número: solo que anotes el tuyo. No sabe si quedan otros datos personales, y no lee tu lista ni tu nota. Para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar una comilla, un paréntesis o los dos puntos del `if`. Con `indent`, sobran o faltan espacios al comienzo.
- **«¿Está el return al final?»:** `return limpias` va al final de la función, alineado con el `for`.
- **Los lugares no cambian:** guardá el archivo. Si la regla no encuentra nada, comparala con una nota: `\d` es una cifra, y adelante de las comillas va una `r`.
- **«todavía quedan notas repetidas»:** el `if nota in limpias` tiene que estar antes de `limpias.append(nota)` y después de `re.sub`.
- **«(nunca vio ese comienzo)»:** el modelo no leyó esas cuatro últimas palabras juntas. No es un error.
- **Rompiste `limpieza.py` y no sabés cómo volver:** `cp plantilla_es.py trabajo/limpieza.py` la deja como al comienzo. Guardá antes lo que quieras conservar.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«queda un pedazo de los códigos»:** tu regla borra menos de cuatro cifras. Cada `\d` es una; `{4}` quiere decir cuatro veces.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba la solución en los dos idiomas, otras limpiezas que valen y otras que no, comprueba el modelo con una cuenta aparte y resuelve trescientas rondas.
