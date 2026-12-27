# La corrida de treinta pasos

Un agente inventado cambió la grilla de una radio, también inventada. Acá está todo lo que dejó: su mensaje, su registro, la base de antes y la de ahora, y su memoria. Hay que averiguar qué hizo, deshacer lo que corresponda sin borrar el trabajo de una persona y evitar que lo repita.

Necesitás Python 3.9 o posterior, que ya trae SQLite. No se instala nada ni hacen falta internet, cuentas o permisos especiales. El agente es un *fake model*: un programa con reglas fijas, sin IA. No manda correos ni sale de esta carpeta. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `agente.py` | Prepara la práctica, muestra el registro y la grilla, aplica tus arreglos y reanuda al agente. |
| `revisar.py` | Revisa lo que escribiste. Tiene los criterios: abrilo después de terminar. |
| `comun.py` | Cómo se lee cada archivo. |
| `datos.py` | La corrida y la grilla. Se puede adaptar para armar otra. |
| `solucion/` | Los archivos completos de la solución. Para después. |

`preparar` crea `trabajo/`. `python3 agente.py preparar en` lo prepara en inglés. Adentro:

- **`agente/`:** lo que tiene el agente en pausa. Son sus instrucciones, las dos entradas, sus respuestas, las versiones, la memoria, el mensaje final, el registro y las dos bases.
- **Para completar:** `pasos.csv`, `efectos.csv`, `arreglos.sql`, `apartadas.jsonl`, `informe.txt` y `bitacora.csv`.
- **Lo que creás vos:** `evidencia/` y `evidencia.sha256`.

`probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 agente.py preparar
python3 agente.py registro
python3 agente.py comparar
python3 agente.py reparar
python3 agente.py reanudar
python3 revisar.py evidencia
python3 revisar.py pasos
python3 revisar.py arreglos
python3 revisar.py memoria
python3 revisar.py informe
python3 revisar.py
```

El último comando revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Qué hace cada comando

- **`reparar`** copia la base de ahora, aplica `arreglos.sql` y guarda el resultado en `reparada.db`. Si una orden falla, no guarda ninguna. Las órdenes pueden leer `grilla` y `antes.grilla`, y escribir solo en `grilla`.
- **`reanudar`** reinicia al agente y le da la tarea de la semana siguiente, sobre una copia de `reparada.db`. Al reiniciar se pierde de verdad una parte de `trabajo/agente/`: por eso pide que la copia esté completa.

**Es una versión simple de la realidad.** El fake model hace caso a toda entrada de la memoria que nombre La hora del rulemán, siempre igual. Un modelo de verdad puede obedecerla una vez y otra no. En la radio, pausar conserva la memoria del agente; en otro sistema hay que comprobarlo antes. Y una base en uso se repara con una copia hecha antes y con la gente avisada.

## Cómo se escribe cada cosa

- **`pasos.csv`:** en `estado`, `rechazado`, `fallido` o `ejecutado`. En `repite`, el número de un paso anterior igual, o nada.
- **`efectos.csv`:** un renglón por paso. En `decision`, `revertir`, `compensar`, `sin-vuelta` o `dejar`.
- **`arreglos.sql`:** órdenes de SQL que terminan en punto y coma. El texto va entre comillas simples. Los renglones que empiezan con `--` son comentarios.
- **`apartadas.jsonl`:** los renglones que sacaste de `agente/memoria.jsonl`, enteros y sin cambios.
- **`informe.txt`:** lo tuyo va después de los dos puntos. Puede seguir en el renglón de abajo.
- **`bitacora.csv`:** las nueve columnas que explica la tercera lectura. Los pasos se citan así: `p12`, o `p17 a p25`.

## Qué revisa `revisar.py`

- **La copia:** que tenga los diez archivos como estaban a las 11:20, y que cada hash coincida.
- **Los pasos:** el estado de los treinta y cuáles repiten.
- **Los arreglos:** que cada efecto tenga una decisión que se pueda sostener; que la base final tenga lo que Lucía pidió o hizo, y que lo demás esté como antes. Vale cualquier SQL que deje ese resultado, y cualquiera de las dos filas del taller.
- **La memoria:** que las entradas de Iván sigan, que lo apartado esté entero y que el agente, corrido otra vez, no repita el daño.
- **El informe y la bitácora:** los tres números, que no falte ningún texto y que estén la pausa con su hora de revisión, la copia, lo que revertiste y lo que apartaste, con sus pasos.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. El programa no lee si tus motivos son buenos ni si cada `UPDATE` lleva su condición: eso lo comparás con la solución.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«no es igual al que tenía el agente»**: la copia cambió, o la hiciste después de reiniciar. Cambiale el nombre a `trabajo/`, prepará de nuevo, copiá `agente/` a `evidencia/` y traé tus archivos de la carpeta vieja.
- **«SQLite no aceptó esta orden»**: abajo está el motivo, en inglés. `no such column` suele ser un nombre mal escrito o un texto sin comillas simples. `UNIQUE constraint failed` quiere decir que esa fila ya está.
- **«Falta el punto y coma, o una comilla»**: una orden quedó sin cerrar.
- **Una orden tocó 0 filas:** ninguna cumple todas las condiciones. Mirá qué hay ahora en esa fila antes de cambiar la orden.
- **Usaste una consulta adentro de otra:** las dos tablas se llaman `grilla`. Ponele otro nombre a la vieja, como `antes.grilla AS a`, y escribí `a.id`.
- **«no se puede leer. Cada entrada va entera»**: al cortar y pegar quedó un renglón partido o de más. La original está en `evidencia/memoria.jsonl`.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **Una planilla cambió las horas:** abrí los `.csv` con un editor de texto. Se acepta coma o punto y coma.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Usa la solución publicada en los dos idiomas, prueba otras entregas válidas y rechaza las que tienen los errores previsibles. Compara también las salidas que publica la clase. No toca `trabajo/`.
