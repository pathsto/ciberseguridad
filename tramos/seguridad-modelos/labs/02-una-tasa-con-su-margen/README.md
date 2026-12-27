# Una tasa con su margen

Caso ficticio. La Red de Ludotecas Perinola Violeta probó sus modelos y guardó los resultados. Acá están las planillas, un programa que cuenta fallas y calcula el intervalo del 95 %, y otro que muestra qué quiere decir ese 95 %. Todo son archivos de texto con datos inventados: no se corre ningún modelo ni se usa la red.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `datos/mensajes.csv`, `datos/textos.csv` y `datos/dibujos.csv` | Las tres pruebas de la parte 2 |
| `datos/informe-2.csv` y `datos/informe-3.csv` | Las planillas de dos informes de la parte 3. El informe 1 no tiene |
| `tasa.py` | Cuenta filas y fallas, busca casos repetidos y calcula el intervalo |
| `simular.py` | Repite una prueba 10.000 veces con un modelo inventado |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `revisar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

En las planillas, `caso` es el número de cada caso; `esperado`, lo que tenía que salir, y `salio`, lo que salió. Hay una falla cuando no son iguales. Algunas tienen también `grupo` o `texto`.

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                              # arma trabajo/; no pisa una que ya esté
python3 tasa.py contar datos/mensajes.csv     # filas y fallas, en total y por grupo
python3 tasa.py repetidos datos/mensajes.csv  # qué casos están en más de una fila
python3 tasa.py margen 4 20                   # el intervalo de 4 fallas en 20 casos
python3 simular.py 10 20                      # un modelo que falla el 10 %, con 20 casos por prueba
bash check.sh pruebas                         # revisa la parte 2; también: informes, ronda
```

`preparar.sh` arma una ronda al azar. `bash preparar.sh 5` arma siempre la misma, la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-5 bash preparar.sh 5`. `check.sh` sin nada más revisa las tres partes.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`, con los números separados por espacios. Los decimales van con coma o con punto:

```text
ejemplo: 7 50 7,0 26,2     fallas, casos distintos y los dos extremos, en porcentaje y con un decimal
ejemplo: 7 50 no           si no corresponde un intervalo; después del «no» podés anotar el motivo
ejemplo: no                si faltan datos hasta para contar
```

El intervalo es el del 95 % con el método de Wilson, el de `tasa.py`. Se acepta una décima de diferencia.

## Qué revisa y qué no

`check.sh` cuenta de nuevo las planillas y rehace los intervalos. También mira si correspondía ponerlos. No lee los informes que reescribiste ni tu plantilla: para eso están el prompt y la lista de la parte 4.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«No encuentro…»:** entrá a la carpeta del laboratorio y probá de nuevo.
- **«Ya hay una carpeta trabajo»:** ahí están tus respuestas. Si querés empezar de nuevo, cambiale el nombre.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar: la cuenta, el intervalo o si corresponde ponerlo.
- **La hoja de cálculo junta todo en una columna:** al abrir, elegí la coma como separador y UTF-8. O abrí el archivo con un editor de texto.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba el método contra su definición, acepta y rechaza respuestas escritas de varias maneras y resuelve trescientas rondas con otra cuenta.
