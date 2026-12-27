# Saber si un dato estuvo en el entrenamiento

Caso ficticio. La Red de Ludotecas Perinola Violeta entrenó un modelo con las fichas de su préstamo a domicilio. Acá están las fichas, el modelo y los programas que miden cuántas se pueden descubrir mirando cuánta confianza muestra.

**Todo es inventado:** las fichas, los temas y las personas. El modelo es de juguete: cuenta respuestas y las multiplica. Sus números no dicen qué haría otro modelo.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/fichas.csv` | 2000 fichas. `estaba` dice si se usó para entrenar: 1000 sí y 1000 no, por sorteo |
| `datos/temas.txt` | Los 25 temas que ofrece el formulario. Los demás los escribió cada familia |
| `modelo.py` | El modelo: cómo se entrena, su confianza y su sorpresa |
| `medir.py` | Entrena y mide |
| `trabajo/umbral.py` | Tu función. La crea `preparar.sh`, a partir de `plantilla_es.py` o `plantilla_en.py` |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `datos.py` | Lee los archivos. No hace falta tocarlo |
| `generar.py` | Cómo se armaron las fichas. No hace falta correrlo |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                 # arma trabajo/; no pisa una que ya esté
python3 medir.py mirar 0024      # una ficha y la confianza de los dos modelos
python3 medir.py confiado        # el modelo confiado, con el umbral de tu función
python3 medir.py quienes         # a qué fichas descubre el confiado
python3 medir.py suavizado       # el modelo suavizado, con el umbral de tu función
python3 medir.py cambiar-tema    # otra cuenta, contra el suavizado
python3 medir.py categoria       # el confiado, cuando devuelve solo la categoría
python3 medir.py sin-frases      # el confiado, entrenado con «otro» en lugar de los temas propios
python3 medir.py margen 30 1000  # el intervalo del 95 % de 30 en 1000
python3 ronda.py                 # la ronda de la parte 6
bash check.sh confiado           # revisa la parte 3; también: suavizado, categoria, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh es 4` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-4 bash preparar.sh es 4`, y también `TRABAJO=trabajo-4` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`:

```text
confiado-descubiertas: 30        cuántas fichas, no el porcentaje; también vale «30 de 1000»
confiado-promedio: 55,5          el promedio de aciertos, en porcentaje
confiado-utilidad: 500           en cuántas fichas nuevas acierta el tipo de juego
confiado-margen: 2,1 4,3         los dos extremos del intervalo del 95 %
cambiar-tema: 31 12              descubiertas y después acusadas por error; igual en categoria
ronda: 3 2                       cuántas descubre A y después cuántas B
```

Los porcentajes valen con coma o con punto, con un decimal o redondeados al entero.

## Qué revisa y qué no

`check.sh` usa tu `umbral.py` y mide de nuevo. Tu función tiene que acusar por error a 10 de las 1000 que no estaban, en los dos modelos. Vale cualquier manera de calcular el umbral que cumpla eso. No lee tu tabla, tu caso ni tu nota: para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar un paréntesis o un corchete. Con `indent`, sobran o faltan espacios al comienzo.
- **«¿Está el return al final?»:** la función tiene que terminar con `return` y un número.
- **«acusa por error a 11 fichas»:** contaste una de más. La primera de la lista es la `[0]`, así que la décima es la `[9]`.
- **«acusa por error a 1 ficha»:** el renglón está como al comienzo. Guardá el archivo después de cambiarlo.
- **«IndexError»:** pediste un lugar que la lista no tiene. Van del 0 al 999.
- **Rompiste `umbral.py` y no sabés cómo volver:** `cp plantilla_es.py trabajo/umbral.py` la deja como al comienzo.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Compara las medidas con otra cuenta hecha con fracciones exactas, prueba funciones y respuestas que valen y otras que no, y resuelve trescientas rondas.
