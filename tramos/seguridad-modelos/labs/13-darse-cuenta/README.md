# Darse cuenta de que un modelo empeora

Caso ficticio. La Red de Ludotecas Perinola Violeta usa un modelo que manda cada mensaje de su página a una de cuatro bandejas. Acá están doce semanas de mensajes, las respuestas del modelo ya guardadas y los programas para comparar cada semana con las primeras.

**Todo es inventado:** los mensajes, las personas y los teléfonos, que empiezan con 000. El modelo es de juguete y no hace falta correrlo. Las semanas están armadas para que se vean dos casos distintos: sus números no dicen qué pasaría con otro modelo.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/registro.csv` | Los mensajes de las semanas 1 a 6, 200 por semana, con la bandeja que eligió la 1.4 (`salio`) |
| `datos/muestra.csv` | 40 mensajes sorteados por semana, de la 1 a la 6: la bandeja correcta, la que eligió la 1.4 y la que elegiría la 1.3 (`salio_anterior`) |
| `datos/*.guardado` | Lo mismo, de las semanas 7 a 12. Los abre `semanas.py` después de anotar tu regla |
| `semanas.py` | Compara las semanas, abre las últimas y muestra las fallas |
| `trabajo/distancia.py` | Tu función. La crea `preparar.sh`, a partir de `plantilla_es.py` o `plantilla_en.py` |
| `trabajo/regla.txt` | Tus tres umbrales |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `datos.py` | Lee los archivos. No hace falta tocarlo |
| `verificar.py` y `generar.py` | Lo que usa `check.sh`, y cómo se armaron las semanas. Cuentan lo que pasa en las últimas: leelos recién al terminar |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                    # arma trabajo/; no pisa una que ya esté
python3 semanas.py base             # qué hay en la línea de base, las semanas 1 a 3
python3 semanas.py comparar         # la distancia de cada semana, con tu función
python3 semanas.py mirar 5          # qué palabras y bandejas cambiaron más esa semana
python3 semanas.py muestra          # las fallas de cada semana, con las dos versiones
python3 semanas.py fallas 4         # los mensajes de la muestra en los que falló la 1.4
python3 semanas.py azar 9           # cada cuánto se llega a 9 fallas en 40
python3 semanas.py margen 9 40      # el intervalo del 95 % de 9 en 40
python3 semanas.py abrir registro   # anota dos umbrales y abre los mensajes de las semanas 7 a 12
python3 semanas.py abrir muestra    # anota el tercero y abre su muestra
python3 semanas.py resumen          # guarda solo las cuentas de cada semana
python3 semanas.py comparar resumen # mide leyendo solo esas cuentas
python3 ronda.py                    # la ronda de la parte 6
bash check.sh funcion               # revisa la parte 2; también: avisos, muestra, ronda
```

`preparar.sh` arma una ronda al azar; `bash preparar.sh es 4` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-4 bash preparar.sh es 4`, y también `TRABAJO=trabajo-4` antes de `python3 ronda.py` o `bash check.sh`.

## Cómo se escriben la regla y las respuestas

En `trabajo/regla.txt`, un número por renglón, con coma o con punto:

```text
palabras: 0,45         una distancia, entre 0 y 1; igual en bandejas
muestra: 9             cuántas fallas en 40; también vale «9 de 40»
```

En `trabajo/respuestas.txt`:

```text
avisos-palabras: 5 9          los números de las semanas, o ninguna; igual en los otros avisos
margen-8: 2,1 14,3            los dos extremos del intervalo del 95 %
ronda: seguir seguir volver revisar apagar
```

Si querés agregar algo al lado de una semana, ponelo entre paréntesis: `5 (0,45)`. Los porcentajes valen con un decimal o redondeados al entero.

## Qué revisa y qué no

`check.sh` prueba tu función con pares de semanas inventadas y mide de nuevo. Vale cualquier manera de calcular la distancia que dé lo mismo, y cualquier umbral que cumpla las reglas de las partes 3 y 4. Si un umbral no las cumple, `abrir` no abre y dice por qué. No lee tu lista de avisos, tu tabla ni tu nota: para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«Python no lo entiende»:** mirá el renglón que nombra y el anterior. Suele faltar un paréntesis. Con `indent`, sobran o faltan espacios al comienzo.
- **«¿Está el return al final?»:** la función tiene que terminar con `return` y un número.
- **«devuelve solo la diferencia más grande»:** el renglón está como al comienzo. Guardá el archivo después de cambiarlo.
- **«falta la mitad»:** sumaste bien; falta dividir por dos.
- **«el redondeo es de más»:** la cuenta está bien. Sacá el `round` o dejá tres decimales, para poder comparar con el umbral.
- **Rompiste `distancia.py`:** `cp plantilla_es.py trabajo/distancia.py` la deja como al comienzo.
- **«es bajo» o «es alto»:** el umbral no cumple la regla de la práctica. El mensaje dice cuál.
- **«cambió después de abrir»:** `regla.txt` ya no dice lo que anotaste. Volvé a poner los números de `regla-anotada.txt`; si querés otros para adelante, van en tus notas.
- **«Ya está abierto»:** esas semanas ya las abriste. Seguí con `comparar` o `muestra`.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Arma de nuevo las semanas y las compara con las guardadas, mide las distancias con otra cuenta, hecha con fracciones exactas, prueba funciones, umbrales y respuestas que valen y otros que no, y resuelve trescientas rondas.
