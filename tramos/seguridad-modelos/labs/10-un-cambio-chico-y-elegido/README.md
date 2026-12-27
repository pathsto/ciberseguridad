# Un cambio chico y elegido

Caso ficticio. La Red de Ludotecas Perinola Violeta tiene un modelo que mira un dibujo de 16 por 16 puntos y dice si es un círculo o una cruz. Acá están el modelo, con sus pesos a la vista, los dibujos y los programas que los cambian, los muestran y miden qué contesta el modelo.

**Todo es de juguete.** El modelo es una suma de 256 multiplicaciones, y los dibujos los inventa un programa. No sirve para probar un modelo ajeno. Los cambios se usan solo acá, para medir y decidir.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `trabajo/filtro.py` | Tu copia del filtro, la que ajustás en la parte 4. La crea `preparar.sh` |
| `trabajo/respuestas.txt` | La hoja para anotar los resultados |
| `modelo.py` | El modelo: multiplica, suma y contesta. También lo vuelve a entrenar |
| `datos/pesos.json` | Los 256 pesos, uno por punto, en el orden del dibujo |
| `dibujos.py` | Hace los dibujos: 400 para entrenar, 100 para mirar y 200 para la prueba |
| `cambios.py` | Las tres maneras de cambiar un dibujo: al azar, elegido y suave |
| `medir.py` | Muestra y mide |
| `ronda.py` | Muestra la ronda de la parte 6 |
| `filtro.py` | El filtro como viene, sin ajustar. No lo cambies: cambiá tu copia |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `verificar.py` | Lo que usa `check.sh`. Leelo recién al terminar |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                    # arma trabajo/; no pisa una que ya esté
python3 medir.py cambios            # aciertos sin cambios, al azar y elegidos
python3 medir.py ver P-004 20       # un dibujo, el cambio elegido de 20 y la cuenta
python3 medir.py ver P-004 20 azar  # lo mismo con el cambio al azar; también vale suave
python3 medir.py saltos             # cuántos saltos tienen los 100 dibujos para mirar
python3 medir.py filtro             # tu filtro, con dibujos comunes y con cambios de 20
python3 ronda.py                    # la ronda de la parte 6
bash check.sh cambios               # revisa la parte 2; también: suma, filtro, ronda
python3 modelo.py entrenar          # optativo: vuelve a entrenar y compara los pesos
```

`preparar.sh` elige una ronda al azar; `bash preparar.sh 4` arma siempre la de la solución. Para tener dos a la vez, poné otra carpeta: `TRABAJO=trabajo-4 bash preparar.sh 4`, y también `TRABAJO=trabajo-4` antes de los otros comandos.

## Cómo se leen los dibujos y los tamaños

Cada punto va de 0, papel, a 100, tinta. En la pantalla ocupa dos signos: espacio de 0 a 9, `..` de 10 a 19, `::` de 20 a 29, y siguen `--`, `==`, `++`, `**`, `##`, `%%` y `@@`.

Un cambio de tamaño 20 mueve cada punto **hasta** 20, para arriba o para abajo, y nunca lo saca de 0 a 100: un punto en 5 que tiene que bajar 20 baja 5.

## Cómo se escriben las respuestas

Un renglón por resultado, en `trabajo/respuestas.txt`. Los decimales van con coma o con punto:

```text
elegido-10: 45 50 78,6 95,7      cuántos ACIERTA, cuántos hay y los extremos del intervalo
desde: 12                        un tamaño, en números enteros
comunes: 9 50 9,8 30,8           cuántos FRENA tu filtro, cuántos hay y los extremos
pasan-suave: 30 50 12            cuántos PASAN tu filtro, cuántos hay y cuántos pasan y engañan al modelo
ronda: 120 100 -40               los tres puntajes, con su signo
```

El intervalo es el del 95 % con el método de Wilson, el que muestra `medir.py`. Se acepta una décima de diferencia.

## Qué revisa y qué no

`check.sh` vuelve a medir, con tu `trabajo/filtro.py`.

- **Tu filtro:** de los 100 dibujos para mirar frena 5 o menos, y de los 200 cambios elegidos de 20 deja pasar 100 o menos. Para el cambio suave no pide ningún número: solo que anotes el tuyo. Si cambiás la función o `SALTO` en lugar del tope, también vale, mientras cumpla los dos pedidos. Pero Ciro hizo el suave para el filtro de la clase, no para el tuyo: contá el cambio en tu página y decí que falta probarlo con alguien que conozca tu filtro.
- **Lo demás:** que los números sean los que dan los programas y las cuentas de tu ronda.

No lee tu explicación, tu tabla ni tu decisión. Para eso están el prompt y la lista de la parte 5.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **Los dibujos salen torcidos:** ensanchá la ventana. Cada renglón ocupa 70 columnas, y la letra tiene que ser de ancho fijo.
- **«Python no lo entiende» o «no anda»:** mirá el renglón que nombra. `cp filtro.py trabajo/filtro.py` deja tu filtro como al comienzo.
- **«el tope es demasiado bajo» o «demasiado alto»:** cambiá `TOPE`, medí de nuevo y volvé a anotar los tres renglones de la parte 4.
- **«FALTA»:** ese renglón está vacío, o le cambiaste el nombre que va antes de los dos puntos.
- **«REVISAR»:** el mensaje dice qué mirar.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Vuelve a entrenar el modelo, prueba respuestas y filtros que valen y otros que no, y resuelve trescientas rondas con otra cuenta. Todo el azar tiene semilla.
